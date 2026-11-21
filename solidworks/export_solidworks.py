"""CookieBot -> SolidWorks: one .SLDPRT per part and CookieBot.SLDASM with every component in place.

SolidWorks alone can write .SLDPRT, so this runs in two steps:

  1. Linux: cad run cad/body_exports.py          (build123d body shell -> cad/out/body/*.step)
            .venv/bin/python cad/export_solidworks.py step   (CadQuery)
     Writes cad/out/solidworks/: step/*.step, manifest.json and a copy of this script.

  2. Windows, on that folder, either:
     - VBA macro ArmarCookieBot.bas (reads colocaciones.csv): SLDPRT for every part, the
       sub-assemblies TrenTrasero, Direccion, Electronica, Carga, Carroceria and CookieBot.SLDASM on top; or
     - python export_solidworks.py sw [--dir FOLDER] [--visible]   (pywin32, flat CookieBot.SLDASM)

Every part keeps the robot frame (x forward, y left, z up, origin on the ground under the rear axle),
so components are inserted with an identity transform and fixed; repeated parts (columns) share one
.SLDPRT placed by translation. The parts are imported bodies: edit them with direct-edit features
(Move Face, Delete Face, extrude/cut on their faces) or rebuild the feature tree from the dims in
cad/chassis.py.
"""
import argparse, hashlib, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DIR = os.path.join(HERE, "out", "solidworks")
ASM_NAME = "CookieBot"
MACRO = "ArmarCookieBot.bas"
SUBASSEMBLIES = {          # sub-assembly: part-name prefixes; everything else sits directly in CookieBot
    "TrenTrasero": ("housing_", "motor_pinion", "compound_gear", "axle_gear", "REF_NEMA17", "REF_608", "REF_625",
                    "REF_axle", "REF_M5x45", "REF_wheel_R"),
    "Direccion": ("front_beam", "knuckle_", "tie_rod", "drag_link", "servo_mount", "REF_servo", "REF_kingpin", "REF_wheel_F"),
    "Electronica": ("REF_jetson", "REF_standoff", "REF_LD20", "lidar_mount", "REF_TB6600"),
    "Carga": ("cargo_", "REF_load_cell", "REF_HX711", "REF_magnet"),
    "Carroceria": ("shell_", "light_diffuser", "REF_led_strip", "flag_", "REF_flag", "camera_pod", "REF_imx219"),
}


def assembly_of(part):
    for asm, prefixes in SUBASSEMBLIES.items():
        if part.startswith(prefixes):
            return asm
    return ASM_NAME

PRINTED = (0.9, 0.5, 0.15)
REF = (0.6, 0.6, 0.65)
DEVICE_COLORS = {"REF_jetson_nano": (0.1, 0.35, 0.15), "REF_LD20": (0.15, 0.15, 0.16)}
WHITE, BLACK, TYRE = (0.93, 0.93, 0.92), (0.15, 0.16, 0.17), (0.11, 0.11, 0.12)
EXTERIOR = {n: WHITE for n in ("cargo_tub", "cargo_lid", "cargo_roof", "lidar_mount")}                # white PETG
EXTERIOR.update({n: BLACK for n in ("base_plate", "front_beam", "knuckle_L", "knuckle_R", "tie_rod", "drag_link",
                                    "servo_mount", "housing_body", "housing_cover")})                 # black PETG: seen under the skirt
EXTERIOR.update({n: TYRE for n in ("REF_wheel_FL", "REF_wheel_FR", "REF_wheel_RL", "REF_wheel_RR")})
BODY_DIR = os.path.join(HERE, "out", "body")    # written by: cad run body_exports.py


def srgb(hexcol):
    return tuple(int(hexcol[i:i + 2], 16) / 255 for i in (1, 3, 5))


# ================================================================ step 1: Linux, CadQuery
def normalize_step(path, name):
    """Fixed timestamp and product name, so an unchanged part gives a byte-identical STEP (clean git diffs).

    Returns a short hash the macro uses to tell which SLDPRT are out of date.
    """
    with open(path) as f:
        txt = f.read()
    txt = re.sub(r"(FILE_NAME\('[^']*',)'[^']*'", r"\1'2000-01-01T00:00:00'", txt, count=1)
    txt = re.sub(r"PRODUCT\('Open CASCADE STEP translator [^']*',\s*'Open CASCADE STEP translator [^']*'",
                 f"PRODUCT('{name}','{name}'", txt)
    with open(path, "w", newline="\n") as f:
        f.write(txt)
    return hashlib.sha1(txt.encode()).hexdigest()[:12]


def export_steps(out_dir):
    import cadquery as cq
    sys.path.insert(0, HERE)
    import chassis as ch
    import transmission as tr
    import electronics as el

    step_dir = os.path.join(out_dir, "step")
    shutil.rmtree(step_dir, ignore_errors=True)       # no stale STEPs from renamed parts
    os.makedirs(step_dir)
    parts = ch.build(0.0)
    tprinted, trefs = tr.placed()
    trans = {n: tr.to_robot(s) for n, s in {**tprinted, **trefs}.items()}
    refs = ch.refs()
    dev = ch.devices()

    files, comps = {}, []

    def add_file(name, shape, color):
        color = EXTERIOR.get(name, color)
        path = os.path.join(step_dir, f"{name}.step")
        cq.exporters.export(shape, path)
        h = normalize_step(path, name)
        h = hashlib.sha1(f"{h}{color}".encode()).hexdigest()[:12]      # a colour change also makes the macro offer a reimport
        files[name] = {"step": f"step/{name}.step", "color": list(color), "hash": h}

    def add_comp(file, xyz=(0.0, 0.0, 0.0)):
        comps.append({"file": file, "asm": assembly_of(file), "translate_mm": list(xyz)})

    # repeated parts: one file at the origin, placed by translation
    for kind, (z0, z1) in {"column_lower": (ch.PLATE_TOP, ch.DECK2_Z), "column_upper": (ch.DECK2_Z + ch.DECK_T, ch.DECK3_Z),
                           "column_cargo": (ch.DECK3_TOP, ch.CARGO_Z0)}.items():
        add_file(kind, ch.column(z0, z1), PRINTED)
        for x, y in ch.COLS:
            add_comp(kind, (x, y, 0.0))
    add_file("REF_standoff_M2_5", ch.hexpocket(5.0, 0, 0, ch.DECK3_TOP, ch.DECK3_TOP + ch.JETSON_STANDOFF), REF)
    for sx in (-1, 1):
        for sy in (-1, 1):
            add_comp("REF_standoff_M2_5", (ch.JETSON_C[0] + sx * ch.JETSON["px"] / 2, ch.JETSON_C[1] + sy * ch.JETSON["py"] / 2, 0.0))
    refs = {n: s for n, s in refs.items() if not n.startswith("REF_standoff")}
    for n, s in parts.items():
        if n.startswith("column_"):
            continue
        add_file(n, s, PRINTED)
        add_comp(n)
    for n, s in trans.items():
        add_file(n, s, REF if n.startswith("REF") else PRINTED)
        add_comp(n)
    for n, s in refs.items():
        add_file(n, s, REF)
        add_comp(n)
    for n, d in dev.items():                         # fused to one solid, so SolidWorks opens a part, not an assembly
        add_file(n, el.fused(d), DEVICE_COLORS[n])
        add_comp(n)
    import body_dims
    for n, col in body_dims.BODY_PARTS.items():      # build123d body shell, exported by body_exports.py
        src = os.path.join(BODY_DIR, f"{n}.step")
        if not os.path.exists(src):
            sys.exit(f"missing {src}: run `cad run body_exports.py` first")
        add_file(n, cq.importers.importStep(src), srgb(col))
        for xyz in body_dims.BODY_PLACEMENTS.get(n, [(0.0, 0.0, 0.0)]):      # camera pods: one file, two places
            add_comp(n, xyz)

    manifest = {"assembly": ASM_NAME, "units": "mm", "files": files, "components": comps}
    with open(os.path.join(out_dir, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    write_placements(os.path.join(out_dir, "colocaciones.csv"), files, comps)
    shutil.copy(os.path.abspath(__file__), os.path.join(out_dir, os.path.basename(__file__)))
    shutil.copy(os.path.join(HERE, MACRO), os.path.join(out_dir, MACRO))
    print(f"{len(files)} parts, {len(comps)} components -> {out_dir}")
    print(f"Copy that folder to the SolidWorks PC and run {MACRO} (or: python export_solidworks.py sw)")


def write_placements(path, files, comps):
    """CSV for the VBA macro: sub-assembly rows first, then CookieBot, which inserts each sub-assembly.

    asm,instancia,componente,tipo,r00..r22 (rotation, row-major),tx,ty,tz (mm),r,g,b,hash (of the STEP; empty for sub-assemblies)
    """
    rows = []
    for asm in list(SUBASSEMBLIES) + [ASM_NAME]:
        mine = [c for c in comps if c["asm"] == asm]
        for i, c in enumerate(mine, 1):
            rows.append((asm, f"{c['file']}-{i}", c["file"], "pieza", c["translate_mm"], files[c["file"]]["color"], files[c["file"]]["hash"]))
    for asm in SUBASSEMBLIES:
        rows.append((ASM_NAME, asm, asm, "ensamblaje", (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), ""))
    head = ["asm", "instancia", "componente", "tipo"] + [f"r{i}{j}" for i in range(3) for j in range(3)] + ["tx", "ty", "tz", "r", "g", "b", "hash"]
    with open(path, "w", newline="") as f:
        f.write(",".join(head) + "\r\n")
        for asm, inst, comp, kind, xyz, rgb, h in rows:
            nums = [1, 0, 0, 0, 1, 0, 0, 0, 1] + list(xyz) + list(rgb)
            f.write(",".join([asm, inst, comp, kind] + [f"{v:.6f}" for v in nums] + [h]) + "\r\n")


# ================================================================ step 2: Windows, SolidWorks API
SW_DOC_PART, SW_DOC_ASSEMBLY = 1, 2
SW_DEFAULT_TEMPLATE_ASSEMBLY = 9               # swUserPreferenceStringValue_e
SW_SAVEAS_CURRENT_VERSION = 0
SW_SAVEAS_SILENT, SW_SAVEAS_SAVE_REFERENCED = 1, 4


def build_solidworks(src_dir, visible):
    import pythoncom
    import win32com.client as w32
    from win32com.client import VARIANT

    def byref_long():
        return VARIANT(pythoncom.VT_BYREF | pythoncom.VT_I4, 0)

    def null_dispatch():
        return VARIANT(pythoncom.VT_DISPATCH, None)

    with open(os.path.join(src_dir, "manifest.json")) as f:
        manifest = json.load(f)
    part_dir = os.path.join(src_dir, "sldprt")
    os.makedirs(part_dir, exist_ok=True)

    sw = w32.Dispatch("SldWorks.Application")
    sw.Visible = True
    sw.CloseAllDocuments(True)
    if not visible:
        sw.DocumentVisible(False, SW_DOC_PART)

    # ---- STEP -> SLDPRT (documents stay open: AddComponents3 needs them loaded)
    part_paths = {}
    for name, info in manifest["files"].items():
        step = os.path.abspath(os.path.join(src_dir, info["step"]))
        target = os.path.join(part_dir, f"{name}.SLDPRT")
        err = byref_long()
        model = sw.LoadFile4(step, "r", sw.GetImportFileData(step), err)
        if model is None:
            raise RuntimeError(f"{name}: STEP import failed (LoadFile4 error {err.value})")
        if model.GetType != SW_DOC_PART:
            raise RuntimeError(f"{name}: STEP opened as type {model.GetType}, expected a part")
        r, g, b = info["color"]
        model.MaterialPropertyValues = VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [r, g, b, 1.0, 1.0, 0.3, 0.3, 0.0, 0.0])
        e, w = byref_long(), byref_long()
        ok = model.Extension.SaveAs(target, SW_SAVEAS_CURRENT_VERSION, SW_SAVEAS_SILENT, null_dispatch(), e, w)
        if not ok:
            raise RuntimeError(f"{name}: SaveAs failed (error {e.value}, warning {w.value})")
        part_paths[name] = target
        print(f"part  {name}.SLDPRT")
    sw.DocumentVisible(True, SW_DOC_PART)

    # ---- assembly
    template = sw.GetUserPreferenceStringValue(SW_DEFAULT_TEMPLATE_ASSEMBLY)
    asm = sw.NewDocument(template, 0, 0, 0)
    if asm is None:
        raise RuntimeError(f"could not create an assembly from template {template!r}")
    names, xforms = [], []
    for c in manifest["components"]:
        x, y, z = (v / 1000.0 for v in c["translate_mm"])          # API works in metres
        names.append(part_paths[c["file"]])
        xforms += [1, 0, 0, 0, 1, 0, 0, 0, 1, x, y, z, 1, 0, 0, 0]
    comps = asm.AddComponents3(
        VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_BSTR, names),
        VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, xforms),
        VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_BSTR, [""] * len(names)))
    if comps is None or len(comps) != len(names):
        raise RuntimeError(f"AddComponents3 placed {0 if comps is None else len(comps)} of {len(names)} components")
    asm.ClearSelection2(True)
    for comp in comps:
        comp.Select4(True, None, False)
    asm.FixComponent()
    asm.ClearSelection2(True)
    asm.ForceRebuild3(False)
    asm.ShowNamedView2("*Isometric", 7)
    asm.ViewZoomtofit2()
    target = os.path.join(src_dir, f"{manifest['assembly']}.SLDASM")
    e, w = byref_long(), byref_long()
    if not asm.Extension.SaveAs(target, SW_SAVEAS_CURRENT_VERSION, SW_SAVEAS_SILENT | SW_SAVEAS_SAVE_REFERENCED, null_dispatch(), e, w):
        raise RuntimeError(f"assembly SaveAs failed (error {e.value}, warning {w.value})")
    print(f"assembly {target}: {len(comps)} components, all fixed")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=("step", "sw"), help="step: export STEP + manifest (Linux); sw: build SLDPRT/SLDASM (Windows)")
    ap.add_argument("--dir", default=None, help="output folder (step) or folder holding manifest.json (sw)")
    ap.add_argument("--visible", action="store_true", help="sw: show each part while it converts")
    a = ap.parse_args()
    if a.mode == "step":
        export_steps(a.dir or DEFAULT_DIR)
    else:
        build_solidworks(os.path.abspath(a.dir or HERE), a.visible)
