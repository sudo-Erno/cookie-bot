# CookieBot en SolidWorks

Piezas y ensamblajes nativos de SolidWorks del CookieBot: `CookieBot.SLDASM` con los subensamblajes TrenTrasero, Direccion, Electronica, Carga y Carroceria.

La Carroceria (v2, estilo Starship: carcasa inferior negra, superior blanca, barra de luz, mástil con banderín) sale de `cad/body.py` (build123d, plugin text-to-cad); el resto, de CadQuery. Armado físico: [`../docs/CORRECTIVO_INSTRUCTIVO_ARMADO.md`](../docs/CORRECTIVO_INSTRUCTIVO_ARMADO.md).

Todo se genera a partir del CAD paramétrico (CadQuery). **No modelar las piezas a mano acá:** los cambios de diseño se hacen en el CAD y se vuelven a exportar.

## Qué hay en esta carpeta

| Archivo | Qué es | Lo genera |
|---|---|---|
| `step/*.step` | Una pieza por archivo, ya ubicada en el sistema del robot | `export_solidworks.py step` (Linux); las de Carroceria pasan antes por `cad run body_exports.py` |
| `colocaciones.csv` | Subensamblaje, posición, color y hash de cada componente | `export_solidworks.py step` |
| `manifest.json` | Lo mismo en JSON (para el modo `sw` en Python) | `export_solidworks.py step` |
| `ArmarCookieBot.bas` | Macro que arma todo en SolidWorks | Copia de `cad/ArmarCookieBot.bas` |
| `sldprt/*.SLDPRT` | Piezas de SolidWorks | La macro (Windows) |
| `sldprt/importados.csv` | Con qué versión del STEP se importó cada pieza | La macro |
| `*.SLDASM` | Ensamblajes | La macro |

Sistema de coordenadas: x hacia adelante, y hacia la izquierda, z hacia arriba, en mm. El origen está en el piso, debajo del centro del eje trasero. Todos los componentes quedan fijos en su lugar.

## Generar los archivos de SolidWorks (Windows)

1. Clonar o actualizar el repo en la PC con SolidWorks y abrir SolidWorks.
2. Opciones > Importar > STEP: **desactivar** "Importar varios cuerpos como piezas".
3. Herramientas > Macro > Nueva. Guardar como `solidworks\ArmarCookieBot.swp`, **dentro de esta carpeta**: la macro busca los archivos en su propia carpeta.
4. En el editor VBA:
   1. Archivo > Importar archivo > `ArmarCookieBot.bas`.
   2. Borrar el módulo vacío que crea SolidWorks.
   3. Herramientas > Referencias: verificar que estén las librerías de SolidWorks ("SldWorks 20xx Type Library" y "SOLIDWORKS 20xx Constant type library").
5. Ejecutar `main` (F5).
6. Al terminar dice "Listo" con la cantidad de piezas importadas. Abrir `CookieBot.SLDASM`.

Las siguientes veces: Herramientas > Macro > Ejecutar > `ArmarCookieBot.swp`.

## Cuando cambia el diseño

1. En Linux, regenerar desde el CAD:
   ```bash
   cd ~/CookieBot/cad
   cad run body_exports.py                                              # carrocería (build123d) -> out/body/*.step
   ../.venv/bin/python chassis.py                                       # piezas + chequeo de interferencias
   ../.venv/bin/python export_solidworks.py step --dir ~/cookie-bot/solidworks
   cad run cookiebot_view.py && cad model interference <id>            # opcional: todo junto en el visor, desde los mismos STEP
   ```
2. Commit y push de `step/`, `colocaciones.csv`, `manifest.json` y `ArmarCookieBot.bas`.
3. En Windows: pull y ejecutar la macro.
   - Las piezas nuevas se importan solas.
   - Si alguna pieza que ya existía cambió (geometría o color), la macro las lista y pregunta si reimportarlas. Si contestás que sí, el SLDPRT viejo se mueve a `sldprt\anterior\`, que no se sube al repo. Lo que hayas editado a mano en SolidWorks queda solo en ese respaldo.
   - Los cinco SLDASM se rehacen siempre.
4. Commit y push de `sldprt/` y los `*.SLDASM`.

Los STEP se exportan con fecha y nombre fijos: si una pieza no cambió, su archivo queda idéntico y git no muestra diferencias.

## Problemas comunes

| Mensaje | Qué hacer |
|---|---|
| "No encuentro ...colocaciones.csv" | La macro (`.swp`) no está guardada en esta carpeta |
| "Hay documentos abiertos con el mismo nombre..." | Archivo > Cerrar todo y volver a correr |
| "se importó como ensamblaje" | Paso 2: desactivar "Importar varios cuerpos como piezas" |
| "No hay plantilla de ensamblaje por defecto" | Opciones > Ubicaciones de archivos / Plantillas predeterminadas: elegir una plantilla de ensamblaje |
| "no pude mover el SLDPRT viejo" | La pieza está abierta en otra ventana: cerrarla y volver a correr |

Alternativa sin macro: `python export_solidworks.py sw` en Windows (necesita `pywin32`). La macro es el camino recomendado.
