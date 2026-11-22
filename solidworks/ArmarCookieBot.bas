Attribute VB_Name = "ArmarCookieBot"
' ArmarCookieBot - arma CookieBot como piezas y ensamblajes nativos de SolidWorks.
'
' Lee colocaciones.csv (lo genera: .venv/bin/python cad/export_solidworks.py step) y:
'   1. convierte cada step\<pieza>.step en sldprt\<pieza>.SLDPRT, con su color.
'      Si el SLDPRT ya existe se conserva, salvo que el STEP haya cambiado: la macro
'      anota en sldprt\importados.csv el hash (STEP + color) con que importo cada pieza, y si
'      el CAD o el color cambiaron pregunta si reimportar. El SLDPRT viejo se mueve a sldprt\anterior\.
'   2. arma TrenTrasero, Direccion, Electronica, Carga y Carroceria, y con ellos CookieBot.SLDASM.
'      Todo esta en el sistema del robot (x adelante, z arriba, origen en el piso
'      bajo el eje trasero); cada componente queda fijo en su lugar. Las columnas y
'      los separadores M2.5 son una sola pieza insertada 4 veces.
'      Carroceria (carcasas, barra de luz, mastil y banderin) sale de cad/body.py
'      (build123d): antes de exportar correr  cad run cad/body_exports.py
'
' Uso: en la PC con SolidWorks, abrir la carpeta solidworks del repo cookie-bot
'   (o una copia de cad\out\solidworks).
'   Herramientas > Macro > Nueva, guardar como solidworks\ArmarCookieBot.swp,
'   en el editor VBA: Archivo > Importar archivo > ArmarCookieBot.bas,
'   borrar el modulo vacio que crea SolidWorks y ejecutar main.
'
' Volver a ejecutarla reemplaza los cinco SLDASM y conserva los SLDPRT.
' RecolorearPiezas: vuelve a poner el color del CSV a los SLDPRT ya importados (si se ven de otro color).
Option Explicit

Dim swApp As SldWorks.SldWorks
Dim baseDir As String, stepDir As String, partDir As String

Sub main()
    Set swApp = Application.SldWorks
    baseDir = swApp.GetCurrentMacroPathFolder & "\"
    stepDir = baseDir & "step\"
    partDir = baseDir & "sldprt\"
    If Dir(baseDir & "colocaciones.csv") = "" Then
        MsgBox "No encuentro " & baseDir & "colocaciones.csv" & vbCrLf & _
               "Corre export_solidworks.py step y guarda la macro en la carpeta solidworks."
        Exit Sub
    End If
    If Dir(partDir, vbDirectory) = "" Then MkDir partDir

    Dim rows As Collection, asmNames As Collection, r As Variant, a As Variant
    Set rows = ReadRows(baseDir & "colocaciones.csv")
    Set asmNames = New Collection
    Dim seen As Object: Set seen = CreateObject("Scripting.Dictionary")
    For Each r In rows
        If Not seen.Exists("asm:" & r(0)) Then seen.Add "asm:" & r(0), True: asmNames.Add r(0)
    Next

    ' muestra que carpeta y que CSV se van a usar: una macro guardada en otra carpeta arma lo de esa carpeta
    Dim lista As String
    For Each a In asmNames
        lista = lista & " " & a
    Next
    If MsgBox("Carpeta: " & baseDir & vbCrLf & _
              "colocaciones.csv: " & rows.Count & " componentes" & vbCrLf & _
              "Ensamblajes:" & lista & vbCrLf & vbCrLf & _
              "Si no aparece Carroceria, esta carpeta tiene la version vieja. Seguir?", _
              vbOKCancel + vbInformation) <> vbOK Then Exit Sub

    Dim busy As String
    busy = OpenConflicts(rows)
    If busy <> "" Then
        MsgBox "Hay documentos abiertos con el mismo nombre que piezas de CookieBot:" & busy & vbCrLf & _
               "SolidWorks no puede abrir dos archivos con el mismo nombre." & vbCrLf & _
               "Cerralos (Archivo > Cerrar todo) y volve a correr la macro."
        Exit Sub
    End If

    Dim existing As String
    For Each a In asmNames
        If Dir(baseDir & a & ".SLDASM") <> "" Then existing = existing & vbCrLf & "  " & a & ".SLDASM"
    Next
    If existing <> "" Then
        If MsgBox("Se van a reemplazar:" & existing & vbCrLf & _
                  "Los cambios hechos en esos ensamblajes se pierden (las piezas no se tocan). Seguir?", _
                  vbYesNo + vbExclamation) <> vbYes Then Exit Sub
        For Each a In asmNames
            swApp.CloseDoc baseDir & a & ".SLDASM"
        Next
    End If

    ' 1) piezas: STEP -> SLDPRT, las que faltan y (si se acepta) las que cambiaron en el CAD
    ' se prueban todas y al final se listan las que fallaron
    Dim done As Object, stale As String, nStale As Long, redo As Boolean
    Set done = ReadImported(partDir & "importados.csv")
    For Each r In rows
        If r(3) = "pieza" And Not seen.Exists("chk:" & r(2)) Then
            seen.Add "chk:" & r(2), True
            If Dir(partDir & r(2) & ".SLDPRT") <> "" Then
                If IsStale(r, done) Then
                    nStale = nStale + 1
                    If nStale <= 15 Then stale = stale & vbCrLf & "  " & r(2)
                End If
            End If
        End If
    Next
    If nStale > 15 Then stale = stale & vbCrLf & "  ... y " & (nStale - 15) & " mas"
    If nStale > 0 Then
        redo = (MsgBox(nStale & " piezas cambiaron en el CAD desde que se importaron, o no se sabe con que version se importaron:" & _
                       stale & vbCrLf & vbCrLf & _
                       "Si: reimportarlas. Cada SLDPRT anterior se mueve a sldprt\anterior\ (lo editado en SolidWorks queda solo ahi)." & vbCrLf & _
                       "No: conservarlas como estan.", vbYesNo + vbQuestion) = vbYes)
    End If

    Dim made As Long, kept As Long, failed As String, why As String, fresh As Boolean
    swApp.DocumentVisible False, swDocPART
    For Each r In rows
        If r(3) = "pieza" And Not seen.Exists("prt:" & r(2)) Then
            seen.Add "prt:" & r(2), True
            why = ""
            fresh = (Dir(partDir & r(2) & ".SLDPRT") = "")
            If Not fresh And redo Then
                If IsStale(r, done) Then
                    why = MoveToBackup(CStr(r(2)))
                    fresh = (why = "")
                End If
            End If
            If fresh Then
                why = ImportPart(r)
                If why = "" Then
                    made = made + 1
                    done(CStr(r(2))) = RowHash(r)
                End If
            ElseIf why = "" Then
                kept = kept + 1
            End If
            If why <> "" Then failed = failed & vbCrLf & "  " & r(2) & ": " & why
        End If
    Next
    WriteImported partDir & "importados.csv", done
    If failed <> "" Then
        swApp.DocumentVisible True, swDocPART
        MsgBox "Piezas importadas: " & made & ", existentes: " & kept & vbCrLf & _
               "No se pudieron convertir:" & failed & vbCrLf & vbCrLf & _
               "No se armaron los ensamblajes. Las piezas convertidas quedan guardadas.", vbExclamation
        Exit Sub
    End If

    ' 2) ensamblajes en orden del CSV: los subensamblajes van antes que CookieBot
    For Each a In asmNames
        If Not BuildAssembly(CStr(a), rows) Then
            swApp.DocumentVisible True, swDocPART
            Exit Sub
        End If
    Next
    swApp.DocumentVisible True, swDocPART

    MsgBox "Listo." & vbCrLf & _
           "Piezas importadas: " & made & ", existentes sin cambios: " & kept & vbCrLf & _
           "Ensamblajes: " & asmNames.Count & " en " & baseDir
End Sub

Function ReadRows(path As String) As Collection
    Dim f As Integer, txt As String, first As Boolean
    Set ReadRows = New Collection
    f = FreeFile
    first = True
    Open path For Input As #f
    Do While Not EOF(f)
        Line Input #f, txt
        If Not first And Len(Trim(txt)) > 0 Then ReadRows.Add Split(txt, ",")
        first = False
    Loop
    Close #f
End Function

Function RowHash(r As Variant) As String
    ' hash del STEP (ultima columna); vacio si el CSV es de una version vieja del exportador
    If UBound(r) >= 19 Then RowHash = Trim(r(19))
End Function

Function IsStale(r As Variant, done As Object) As Boolean
    If Not done.Exists(CStr(r(2))) Then
        IsStale = True
    Else
        IsStale = (done(CStr(r(2))) <> RowHash(r))
    End If
End Function

Function ReadImported(path As String) As Object
    ' sldprt\importados.csv: pieza,hash del STEP con que se importo
    Dim d As Object, f As Integer, txt As String, p As Variant
    Set d = CreateObject("Scripting.Dictionary")
    d.CompareMode = vbTextCompare
    If Dir(path) <> "" Then
        f = FreeFile
        Open path For Input As #f
        Do While Not EOF(f)
            Line Input #f, txt
            p = Split(txt, ",")
            If UBound(p) >= 1 Then d(Trim(p(0))) = Trim(p(1))
        Loop
        Close #f
    End If
    Set ReadImported = d
End Function

Sub WriteImported(path As String, d As Object)
    Dim f As Integer, k As Variant
    f = FreeFile
    Open path For Output As #f
    For Each k In d.Keys
        Print #f, k & "," & d(k)
    Next
    Close #f
End Sub

Function MoveToBackup(partName As String) As String
    ' Devuelve "" si movio el SLDPRT viejo a sldprt\anterior\, o el motivo de la falla.
    Dim src As String, bakDir As String
    src = partDir & partName & ".SLDPRT"
    bakDir = partDir & "anterior\"
    swApp.CloseDoc src
    If Dir(bakDir, vbDirectory) = "" Then MkDir bakDir
    On Error Resume Next
    Name src As bakDir & partName & "_" & Format(Now, "yyyymmdd_hhnnss") & ".SLDPRT"
    If Err.Number <> 0 Then MoveToBackup = "no pude mover el SLDPRT viejo a anterior\ (esta abierto?): " & Err.Description
    On Error GoTo 0
End Function

Function BaseName(fileName As String) As String
    ' nombre de archivo sin carpeta ni extension
    Dim b As String
    b = Mid(fileName, InStrRev(fileName, "\") + 1)
    If InStrRev(b, ".") > 0 Then b = Left(b, InStrRev(b, ".") - 1)
    BaseName = LCase(b)
End Function

Function OpenConflicts(rows As Collection) As String
    ' Documentos abiertos con el nombre de un componente pero desde otra carpeta.
    ' Los importados sin guardar (restos de una corrida fallida) se cierran.
    Dim docs As Variant, d As Variant, r As Variant, p As String, msg As String
    docs = swApp.GetDocuments
    If IsEmpty(docs) Then Exit Function
    For Each d In docs
        p = d.GetPathName
        For Each r In rows
            If p = "" Then
                If BaseName(d.GetTitle) = LCase(r(2)) Then
                    swApp.CloseDoc d.GetTitle
                    Exit For
                End If
            ElseIf BaseName(p) = LCase(r(2)) And LCase(p) <> LCase(CompPath(r)) Then
                msg = msg & vbCrLf & "  " & p
                Exit For
            End If
        Next
    Next
    OpenConflicts = msg
End Function

Function CompPath(r As Variant) As String
    If r(3) = "pieza" Then
        CompPath = partDir & r(2) & ".SLDPRT"
    Else
        CompPath = baseDir & r(2) & ".SLDASM"
    End If
End Function

Function ArrayData(r As Variant) As Variant
    ' Val usa siempre punto decimal, sin importar la configuracion regional
    Dim d(15) As Double, i As Integer
    For i = 0 To 8
        d(i) = Val(r(4 + i))
    Next
    For i = 0 To 2
        d(9 + i) = Val(r(13 + i)) / 1000#     ' mm -> m
    Next
    d(12) = 1#
    ArrayData = d
End Function

Function ImportPart(r As Variant) As String
    ' Devuelve "" si convirtio el STEP, o el motivo de la falla.
    Dim partName As String, stepPath As String, importData As Object, errs As Long, warns As Long
    Dim doc As SldWorks.ModelDoc2, target As String
    partName = r(2)
    stepPath = stepDir & partName & ".step"
    target = partDir & partName & ".SLDPRT"
    If Dir(stepPath) = "" Then
        ImportPart = "falta " & stepPath
        Exit Function
    End If
    Set importData = swApp.GetImportFileData(stepPath)
    Set doc = swApp.LoadFile4(stepPath, "r", importData, errs)
    If doc Is Nothing Then
        ImportPart = "no se pudo importar el STEP (error " & errs & ")"
        Exit Function
    End If
    If doc.GetType <> swDocPART Then
        ImportPart = "se importo como ensamblaje; desactiva 'Importar varios cuerpos como piezas' en Opciones > Importar"
        swApp.CloseDoc doc.GetTitle
        Exit Function
    End If
    Dim paint As String
    paint = PaintPart(doc, r)
    If paint <> "" Then
        ImportPart = "color: " & paint
        swApp.CloseDoc doc.GetTitle
        Exit Function
    End If
    If Not doc.Extension.SaveAs(target, swSaveAsCurrentVersion, swSaveAsOptions_Silent, Nothing, errs, warns) Then
        ' segundo intento con la llamada vieja, que devuelve su propio codigo
        Dim code As Long
        code = doc.SaveAs3(target, swSaveAsCurrentVersion, swSaveAsOptions_Silent)
        If code <> 0 Or Dir(target) = "" Then
            ImportPart = "no se pudo guardar (error " & errs & ", aviso " & warns & ", SaveAs3 " & code & _
                         ", cuerpos " & BodyCount(doc) & ", titulo '" & doc.GetTitle & "'" & _
                         ", solo lectura " & doc.IsOpenedReadOnly & ")"
            swApp.CloseDoc doc.GetTitle
            Exit Function
        End If
    End If
    swApp.CloseDoc doc.GetPathName
End Function

Function PaintPart(doc As SldWorks.ModelDoc2, r As Variant) As String
    ' Pone el color de colocaciones.csv como apariencia de la pieza, opaca, y devuelve "" o lo que fallo.
    ' Lo que se ve y lo que lista Apariencias es la apariencia (RenderMaterial), no el color viejo de
    ' MaterialPropertyValues: el import deja "defaultplastic" y los cuerpos pueden traer la suya.
    Dim ext As SldWorks.ModelDocExtension, part As SldWorks.PartDoc, bodies As Variant, mats As Variant
    Dim rm As SldWorks.RenderMaterial, i As Long, id1 As Long, id2 As Long, vals As Variant, msg As String
    vals = Array(Val(r(16)), Val(r(17)), Val(r(18)), 1#, 1#, 0.3, 0.3, 0#, 0#)
    Set ext = doc.Extension
    Set part = doc

    On Error Resume Next
    mats = ext.GetRenderMaterials2(swAllDisplayState, Empty)
    If Not IsEmpty(mats) Then
        For i = 0 To UBound(mats)
            ext.RemoveDisplayStateSpecificRenderMaterial mats(i), swAllDisplayState, Empty
        Next
    End If
    bodies = part.GetBodies2(swAllBodies, False)
    If Not IsEmpty(bodies) Then
        For i = 0 To UBound(bodies)
            bodies(i).RemoveMaterialProperty2 swAllConfiguration, Empty
        Next
    End If
    Err.Clear

    ' color de la pieza (lo que leen las API viejas)
    ext.SetMaterialPropertyValues vals, swAllConfiguration, Empty
    doc.MaterialPropertyValues = vals
    If Err.Number <> 0 Then msg = msg & " color: " & Err.Description: Err.Clear

    ' apariencia: color liso, sin transparencia, en todos los estados de visualizacion
    Set rm = ext.CreateRenderMaterial(swApp.GetExecutablePath & "\data\graphics\materials\color.p2m")
    If rm Is Nothing Then
        msg = msg & " no se pudo crear la apariencia (" & swApp.GetExecutablePath & "\data\graphics\materials\color.p2m)"
    Else
        rm.PrimaryColor = RGB(CLng(vals(0) * 255), CLng(vals(1) * 255), CLng(vals(2) * 255))
        rm.Transparency = 0#
        Err.Clear
        If Not ext.AddDisplayStateSpecificRenderMaterial(rm, swAllDisplayState, Empty, id1, id2) Then
            msg = msg & " no se pudo aplicar la apariencia"
        End If
        If Err.Number <> 0 Then msg = msg & " apariencia: " & Err.Description: Err.Clear
    End If
    On Error GoTo 0
    doc.GraphicsRedraw2
    PaintPart = Trim(msg)
End Function

Sub RecolorearPiezas()
    ' Vuelve a poner a cada sldprt\<pieza>.SLDPRT el color de colocaciones.csv, sin reimportar.
    ' Despues correr main para rearmar los ensamblajes.
    Set swApp = Application.SldWorks
    baseDir = swApp.GetCurrentMacroPathFolder & "\"
    partDir = baseDir & "sldprt\"
    Dim rows As Collection, r As Variant, seen As Object, doc As SldWorks.ModelDoc2
    Dim errs As Long, warns As Long, n As Long, failed As String, before As String, v As Variant, why As String
    Set rows = ReadRows(baseDir & "colocaciones.csv")
    Set seen = CreateObject("Scripting.Dictionary")
    swApp.CloseAllDocuments True
    For Each r In rows
        If r(3) = "pieza" And Not seen.Exists(r(2)) Then
            seen.Add r(2), True
            Set doc = swApp.OpenDoc6(partDir & r(2) & ".SLDPRT", swDocPART, swOpenDocOptions_Silent, "", errs, warns)
            If doc Is Nothing Then
                failed = failed & vbCrLf & "  " & r(2) & " (no abre, error " & errs & ")"
            Else
                If before = "" Then
                    v = doc.MaterialPropertyValues
                    If Not IsEmpty(v) Then before = r(2) & " tenia " & Format(v(0), "0.00") & ", " & Format(v(1), "0.00") & ", " & _
                                                   Format(v(2), "0.00") & ", transparencia " & Format(v(7), "0.00")
                End If
                why = PaintPart(doc, r)
                If why <> "" Then
                    failed = failed & vbCrLf & "  " & r(2) & " (" & why & ")"
                ElseIf doc.Save3(swSaveAsOptions_Silent, errs, warns) Then
                    n = n + 1
                Else
                    failed = failed & vbCrLf & "  " & r(2) & " (no guarda, error " & errs & ")"
                End If
                swApp.CloseDoc doc.GetPathName
            End If
        End If
    Next
    MsgBox "Piezas recoloreadas: " & n & vbCrLf & before & IIf(failed = "", "", vbCrLf & "Fallaron:" & failed) & vbCrLf & vbCrLf & _
           "Ahora correr main para rearmar los ensamblajes."
End Sub

Function BodyCount(doc As SldWorks.ModelDoc2) As Long
    Dim part As SldWorks.PartDoc, bodies As Variant
    Set part = doc
    bodies = part.GetBodies2(swAllBodies, False)
    If Not IsEmpty(bodies) Then BodyCount = UBound(bodies) + 1
End Function

Function OpenComponent(path As String) As SldWorks.ModelDoc2
    Dim doc As SldWorks.ModelDoc2, errs As Long, warns As Long, t As Long
    Set doc = swApp.GetOpenDocumentByName(path)
    If doc Is Nothing Then
        If LCase(Right(path, 7)) = ".sldprt" Then t = swDocPART Else t = swDocASSEMBLY
        Set doc = swApp.OpenDoc6(path, t, swOpenDocOptions_Silent, "", errs, warns)
    End If
    If doc Is Nothing Then MsgBox "No pude abrir " & path & " (error " & errs & ")"
    Set OpenComponent = doc
End Function

Function BuildAssembly(asmName As String, rows As Collection) As Boolean
    Dim r As Variant, c As Variant, errs As Long, warns As Long
    ' AddComponent5 necesita cada componente abierto en memoria
    For Each r In rows
        If r(0) = asmName Then
            If OpenComponent(CompPath(r)) Is Nothing Then Exit Function
        End If
    Next

    Dim doc As SldWorks.ModelDoc2, asm As SldWorks.AssemblyDoc
    Set doc = swApp.NewDocument(swApp.GetUserPreferenceStringValue(swDefaultTemplateAssembly), 0, 0, 0)
    If doc Is Nothing Then
        MsgBox "No hay plantilla de ensamblaje por defecto (Opciones > Plantillas predeterminadas)."
        Exit Function
    End If
    Set asm = doc

    Dim mu As SldWorks.MathUtility, comp As SldWorks.Component2, comps As New Collection
    Set mu = swApp.GetMathUtility
    For Each r In rows
        If r(0) = asmName Then
            Set comp = asm.AddComponent5(CompPath(r), swAddComponentConfigOptions_CurrentSelectedConfig, _
                                         "", False, "", 0, 0, 0)
            If comp Is Nothing Then
                MsgBox "No pude insertar " & CompPath(r) & " en " & asmName
                Exit Function
            End If
            comp.Transform2 = mu.CreateTransform(ArrayData(r))
            comps.Add comp
        End If
    Next

    doc.ClearSelection2 True
    For Each c In comps
        c.Select4 True, Nothing, False
    Next
    asm.FixComponent
    doc.ClearSelection2 True
    doc.ForceRebuild3 False
    doc.ShowNamedView2 "*Isometric", 7
    doc.ViewZoomtofit2

    ' SaveReferenced: sin esto, una pieza con cambios pendientes cancela el guardado en silencio
    Dim target As String, opts As Long, code As Long
    target = baseDir & asmName & ".SLDASM"
    opts = swSaveAsOptions_Silent Or swSaveAsOptions_SaveReferenced
    If Not doc.Extension.SaveAs(target, swSaveAsCurrentVersion, opts, Nothing, errs, warns) Then
        code = doc.SaveAs3(target, swSaveAsCurrentVersion, opts)
        If code <> 0 Or Dir(target) = "" Then
            MsgBox "No pude guardar " & target & vbCrLf & _
                   "error " & errs & ", aviso " & warns & ", SaveAs3 " & code & vbCrLf & _
                   "componentes con cambios sin guardar:" & DirtyComponents(comps), vbExclamation
            Exit Function
        End If
    End If
    BuildAssembly = True
End Function

Function DirtyComponents(comps As Collection) As String
    Dim c As Variant, m As SldWorks.ModelDoc2, seen As Object, msg As String
    Set seen = CreateObject("Scripting.Dictionary")
    For Each c In comps
        Set m = c.GetModelDoc2
        If Not m Is Nothing Then
            If m.GetSaveFlag And Not seen.Exists(m.GetTitle) Then
                seen.Add m.GetTitle, True
                msg = msg & vbCrLf & "  " & m.GetTitle
            End If
        End If
    Next
    If msg = "" Then msg = " ninguno"
    DirtyComponents = msg
End Function
