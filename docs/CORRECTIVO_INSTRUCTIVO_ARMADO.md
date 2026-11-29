> **Reemplazado.** La guía completa y actualizada está en [`ARMADO.md`](ARMADO.md), con [`IMPRESION_3D.md`](IMPRESION_3D.md) y [`COMPONENTES.md`](COMPONENTES.md). Este correctivo queda como registro de los cambios de la v2.

# CookieBot v2 — Correctivo del instructivo de armado (carrocería estilo Starship)

**Fecha:** 2026-11-21. **Corrige a:** `~/CookieBot/docs/MANUAL.md` (secciones 1, 2, 3, 5, 7, 8, 10 y 12). Lo que no se nombra acá sigue igual que en el manual.

**Qué cambió:** el robot deja de ser un marco abierto de niveles y pasa a tener carrocería cerrada, inspirada en los robots de reparto de Starship Technologies: carcasa inferior negra con nariz inclinada y barra de luz, carcasa superior blanca a ras de la tapa, dos cámaras estéreo IMX219-160 al frente, mástil con banderín naranja y pedestal cerrado para el LiDAR. **La mecánica no cambia:** transmisión, dirección, niveles, caja de carga y balanza son los mismos.

**Estado:** verificado por software, no impreso ni probado. Ver la sección 9 para los chequeos hechos y los que faltan.

| Frente | Atrás |
|---|---|
| ![Frente](img/cookiebot_v2_frente.png) | ![Atrás](img/cookiebot_v2_atras.png) |

Sistema de coordenadas (igual que el manual): x hacia adelante, y hacia la izquierda, z hacia arriba, en mm. Origen en el piso, debajo del centro del eje trasero.

---

## 1. Cambios respecto del manual

| Pieza | Cambio | Motivo |
|---|---|---|
| `shell_lower` (nueva) | Carcasa inferior negra, z 20 a 120 | Cubre placa base y nivel medio |
| `shell_upper` (nueva) | Carcasa superior blanca, z 120 a 314.7, a ras de tapa y techo | Cubre nivel superior y caja |
| `light_diffuser` (nueva) | Difusor de la barra de luz delantera | Luz de presencia |
| `flag_pennant` (nueva) | Banderín naranja con manguito | Visibilidad en la vereda |
| `camera_pod` (nueva, ×2) | Marco negro de cada cámara: se pega en la ventana de la carcasa superior y la cámara se atornilla detrás | Par estéreo frontal (reemplaza las cámaras USB del manual) |
| `deck_mid`, `deck_top` | 4 bloques debajo de cada uno, con inserto M3 horizontal | Fijación de las carcasas |
| `lidar_mount` | Pared perimetral de 2 mm (pedestal cerrado), con muesca para la cola del LD20 | Esconde soporte y cable |
| Colores | Tapa, techo, cubeta y `lidar_mount` en blanco. Placa base, viga, manguetas, barras, soporte del servo y caja de engranajes en negro | Se ven por debajo de la carcasa |
| Ventilador de 40 × 10 de la Jetson | Pasa de opcional a **obligatorio** | La carcasa encierra la Jetson |
| Orden de armado | Las carcasas se montan **antes** que la caja de carga | Bajan desde arriba sobre la pila de niveles |

---

## 2. Datos que cambian

| Dato | Antes | Ahora |
|---|---|---|
| Largo × ancho × alto | ~257 × 205 × 367 | ~257 × 205 × 367 hasta el LiDAR; 571 hasta la punta del mástil |
| Peso del robot vacío | ~3.1 kg | ~3.7 kg (+0.6 kg de carrocería) |
| Fuerza necesaria a plena carga | ~14 N | ~15 N (rodadura ~3.2 + rampa de 5° ~7.4 + aceleración de 0.5 m/s² ~4.4) |
| Margen de empuje (21 N disponibles) | ~1.5× | **~1.4×** |
| Centro de gravedad con 5 kg | z ≈ 205 | z ≈ 203: la carcasa (~0.57 kg) tiene su centro a z ≈ 170. El vuelco lateral no empeora |
| Radio de giro, dirección, velocidad | — | Sin cambios |

---

## 3. Lista de materiales: agregados

### 3.1 Piezas impresas nuevas o modificadas

Las masas son de la pieza maciza. Las carcasas son casi todo pared (2.5 mm = 6 perímetros), así que su masa real es parecida a la maciza.

| Archivo | Cant. | Tamaño | Masa | Material |
|---|---|---|---|---|
| `shell_lower` | 1 | 217 × 154 × 100 | 177 g | PETG negro |
| `shell_upper` | 1 | 205 × 163 × 195 | 391 g | PETG blanco |
| `light_diffuser` | 1 | 110 × 16 × 8 | 6 g | PETG natural o transparente |
| `flag_pennant` | 1 | 115 × 60 × 9 | 10 g | PETG naranja (o tela, ver 7.6) |
| `camera_pod` | 2 | 30 × 30 × ~10 | ~4 g c/u | PETG negro. **Esperar a medir la cámara (sección 4)** |
| `deck_mid` (modificada) | 1 | 180 × 140 × 14 | 126 g | Cualquier color |
| `deck_top` (modificada) | 1 | 180 × 140 × 14 | 129 g | Cualquier color |
| `lidar_mount` (modificada) | 1 | 81 × 48 × 23 | 32 g | PETG blanco |

**Filamento (reemplaza la compra de la sección 3.1 del manual):**
- 2 rollos de PETG blanco de 1 kg: cubeta, tapa, techo, `lidar_mount` y carcasa superior suman ~1.09 kg.
- 1 rollo de PETG negro: carcasa inferior, placa base, caja de engranajes, viga, manguetas, barras y soporte del servo (~0.62 kg).
- 1 rollo de cualquier color para el resto: engranajes, columnas, niveles y piso balanza.
- Restos de PETG natural (difusor) y naranja (banderín).

### 3.2 Ferretería y electrónica nuevas

| Componente | Cant. | Uso |
|---|---|---|
| Inserto roscado de latón para termofijar, M3 × 5.7 | 8 | 4 en `deck_mid` y 4 en `deck_top` (agujero de Ø4.0 × 6) |
| Tornillo M3 × 10 cabeza botón (ISO 7380) | 6 | 4 en la carcasa inferior y 2 atrás en la superior |
| Tornillo M3 × 12 cabeza botón (ISO 7380) | 2 | Laterales de la carcasa superior |
| Tira LED WS2812B de 5 V, 10 mm de ancho, 60 LED/m | 6 LED (100 mm) | Barra de luz |
| Resistencia de 330 Ω | 1 | En serie con el dato de la tira |
| Capacitor electrolítico de 1000 µF × 10 V | 1 | Entre 5 V y GND, en la punta de la tira |
| Ficha JST-SM de 3 pines (macho + hembra) | 1 | Desconectar la tira al sacar la carcasa |
| Varilla de fibra de carbono Ø4 × 300 (maciza o tubo) | 1 | Mástil |
| Ventilador de 5 V, 40 × 10 mm, para la Jetson | 1 | Ahora obligatorio |
| Cámara Waveshare IMX219-160 (CSI, 160° en diagonal) | 2 | Reemplazan las 2 cámaras USB de la BOM del manual |
| Cable plano CSI de 15 pines, paso 1 mm, **300 mm** | 2 | El de 16 cm que viene con la cámara no llega a la Jetson |
| Tornillo autorroscante para plástico M2 × 6 | 8 | Cámara al `camera_pod` |
| Adhesivo epoxi de 5 minutos o cianoacrilato | — | Difusor y banderín |

---

## 4. Verificaciones antes de imprimir (se suman a la sección 4 del manual)

- [ ] **Insertos:** medir el diámetro del moleteado. El agujero es de Ø4.0 (valor típico para insertos M3 × 5.7 en PETG). Si tus insertos piden otro, cambiar `INSERT_D` en `cad/body_dims.py` y regenerar.
- [ ] **Tira LED:** medir ancho y espesor. Diseño: 10 × 3 mm detrás del difusor, en ventanas de 10 mm de alto.
- [ ] **Cámaras IMX219-160 (bloquea solo a `camera_pod`).** Waveshare publica la placa (25 × 24 mm), pero **no** publica los agujeros, la posición ni el tamaño de la lente. El diseño usa valores provisorios (patrón de la Raspberry Pi Camera v2). Medir con calibre y corregir en `cad/body_dims.py`:
  - Distancia entre agujeros, horizontal y vertical, y su diámetro (provisorio: 21 × 12.5, Ø2.2) → `CAM_HOLES`.
  - Distancia de la fila de agujeros de arriba al borde superior de la placa (provisorio: 2) → `CAM_HOLE_ROW_Z`.
  - Altura del centro de la lente respecto del centro de la placa (provisorio: 0) → `CAM_LENS_DZ`.
  - Diámetro de la lente y altura de su frente sobre la placa (provisorio: Ø8 y 9 mm) → `CAM_LENS_D`, `CAM_LENS_H`.

  La ventana de la carcasa (26 × 26) ya absorbe estas diferencias: **se puede imprimir `shell_upper` antes de medir**. Después de corregir, regenerar y reimprimir solo los dos `camera_pod`.
- [ ] **Varilla del mástil:** el alojamiento es de Ø4.2 × 25. Para una varilla de otra medida, cambiar `MAST_D` en `cad/body_dims.py`.

---

## 5. Impresión (correcciones a la sección 5)

### 5.1 Parámetros de las carcasas

| Parámetro | Valor |
|---|---|
| Perímetros | 6 (la pared es de 2.5 mm: queda maciza) |
| Puentes | Activar los ajustes de puente del slicer: hay ventanas de 28 mm y ranuras de 4 mm |
| Soportes | Ninguno en la carcasa superior. En la inferior, solo "sobre la cama" si el slicer los pide bajo los pads de los tornillos (~5 cm³) |
| Brim | 5 mm en la carcasa superior (alta y de pared fina) |

### 5.2 Placas nuevas y modificadas

| # | Placa | Orientación | Notas |
|---|---|---|---|
| 8 (corrige) | `deck_mid` | **Cara superior sobre la cama**: los bloques quedan hacia arriba | Antes era "plano". Los agujeros de los insertos quedan horizontales |
| 9 (corrige) | `deck_top` | Igual que `deck_mid` | |
| 6 (corrige) | `lidar_mount` | Placa sobre la cama, pared y postes hacia arriba | PETG blanco |
| 13 | `shell_lower` | **Boca abajo**: el borde superior (z 120) sobre la cama | Así la nariz (piso a 45°) y la muesca del eje se imprimen sin soporte. En una Ender 3 (220 × 220) ponerla en diagonal: de frente entra con solo 1.5 mm de margen |
| 14 | `shell_upper` | Derecha: el borde inferior (z 120) sobre la cama | La impresión más alta (195 mm). Usar cerramiento si es posible |
| 15 | `light_diffuser` | La cara plana grande (el ala) sobre la cama, lengüetas hacia arriba | PETG natural; 2 perímetros, 100 % de relleno, para que difunda parejo |
| 16 | `flag_pennant` | Plano, con el manguito acostado sobre la cama | Diseñado para apoyar plano |
| 17 | 2 × `camera_pod` | La cara exterior (la lengüeta que queda al ras) sobre la cama, postes hacia arriba | PETG negro, 100 % de relleno. Sale después de medir las cámaras |

- [ ] Placas 13 a 16 impresas, y placas 6, 8 y 9 reimpresas si ya las tenías de la versión anterior.

---

## 6. Post-proceso (se suma a la sección 6)

- [ ] **Insertos en los niveles:** con el soldador a ~230 °C (con punta para insertos si tenés), presionar cada inserto en los 4 bloques de `deck_mid` y de `deck_top` hasta que quede al ras de la cara del bloque. Mantenerlo derecho: el tornillo entra horizontal desde la carcasa.
- [ ] Repasar a mano con mecha de 3.4 los 8 agujeros de las carcasas.
- [ ] Repasar con mecha de 4.2 el alojamiento del mástil (atrás a la izquierda, arriba).
- [ ] **Difusor:** probar en seco que las tres lengüetas entran en las tres ventanas y quedan al ras por fuera. Si entran justo, lijar las lengüetas, no las ventanas.

---

## 7. Armado mecánico (correcciones a la sección 7)

Las secciones 7.1 (caja de engranajes), 7.2 (placa base) y 7.3 (dirección) no cambian. **Cambia el orden a partir de 7.4.**

### 7.4 Niveles (corrige)

Igual que en el manual, más:

- [ ] Antes de enhebrar los niveles, verificar que los insertos estén colocados (sección 6). Los bloques van **hacia abajo**: dos sobre el borde trasero (y = ±30) y uno en cada costado (x = 50).
- [ ] **Interruptor y carga, frente al puerto trasero.** La carcasa tapa el nivel medio. El interruptor, la ficha XT60 de la batería y la ficha de balanceo tienen que quedar al alcance del puerto trasero (ovalado de 56 × 20, centrado, z 95 a 115). Fijarlos con cinta doble faz espumosa o precintos en la zona libre del nivel medio entre x −45 y −22, y −10 a +55 (detrás de la batería y a la izquierda del Arduino). Si hace falta, alargar los cables del interruptor.
- [ ] **Ventilador de la Jetson:** atornillarlo al disipador (obligatorio).
- [ ] **Cable de la barra de luz:** dejar preparado en el nivel medio un cable de 3 hilos de ~30 cm con la ficha JST-SM **hembra**: 5 V del conversor de 5 V, GND común y el dato al pin **D7** del Arduino a través de la resistencia de 330 Ω. Llevarlo hacia el frente del nivel medio.
- [ ] Hacer y probar todo el cableado de los niveles (sección 8) **antes** de seguir: con las carcasas puestas no se llega.

### 7.5 Carrocería (nueva)

Las carcasas bajan desde arriba sobre la pila de niveles, con la caja de carga todavía sin montar. Se verificó que pasan sin tocar nada.

**Barra de luz**

- [ ] Pegar el difusor desde adentro de la carcasa inferior: las tres lengüetas en las tres ventanas de la nariz, al ras por fuera. Epoxi o cianoacrilato en el ala, no en las lengüetas.
- [ ] Pegar la tira de 6 LED sobre la cara interna del difusor, con los LED hacia afuera y la flecha de datos apuntando hacia el lado del cable.
- [ ] Soldar a la entrada de la tira: el capacitor de 1000 µF entre 5 V y GND (respetar la polaridad), y 3 hilos de ~15 cm con la ficha JST-SM **macho**.

**Carcasa inferior (negra)**

- [ ] Bajarla desde arriba, con la nariz hacia adelante. Las muescas en U de los costados calzan sobre el eje trasero.
- [ ] Antes de que llegue abajo, conectar la ficha JST-SM de la barra de luz.
- [ ] Alinear los 4 agujeros (2 atrás, 1 en cada costado) con los insertos de `deck_mid` y colocar **4 × M3 × 10** de cabeza botón. Apretar a mano, sin forzar: es plástico contra latón.
- [ ] Girar la dirección a tope hacia los dos lados: las ruedas delanteras deben quedar a ~10 mm de los costados de la carcasa.
- [ ] Mirar por el puerto trasero: el interruptor y las fichas de carga deben verse y alcanzarse con los dedos.

**Cámaras (antes de la carcasa superior)**

- [ ] Pegar cada `camera_pod` desde adentro de la carcasa superior, en las dos ventanas del frente: la lengüeta queda al ras por fuera y el ala apoya contra la pared. Epoxi en el ala.
- [ ] Conectar el cable CSI de 300 mm a cada cámara, con los contactos según la ficha de Waveshare.
- [ ] Atornillar cada cámara a los 4 postes de su pod con 4 × M2 × 6 autorroscantes, con la lente metida en el agujero del pod: el frente de la lente queda al ras de la carcasa. Cámara **izquierda** (+y) = `camera_left`, **derecha** = `camera_right`.
- [ ] No tocar ni enfocar las lentes después de calibrar.

**Carcasa superior (blanca)**

- [ ] Antes de bajarla, conectar los dos cables CSI a la Jetson: **izquierda → CAM0, derecha → CAM1**, con el lado metálico del cable hacia el disipador (según Waveshare). Los 300 mm dejan ~10 cm de juego para bajar la carcasa con los cables puestos.
- [ ] Bajarla desde arriba hasta que apoye sobre la inferior, con el chaflán trasero atrás y el alojamiento del mástil a la izquierda. Guiar los cables CSI por encima de `deck_top`, lejos del disipador y sin doblarlos en ángulo vivo.
- [ ] Tornillos en los insertos de `deck_top`: **2 × M3 × 10 atrás** y **2 × M3 × 12 a los costados**. Los laterales tienen que ser de 12: la pared está más lejos del inserto y con 10 entrarían apenas 3 mm.

### 7.6 Caja de carga (corrige la 7.5 del manual)

Igual que en el manual, con estas diferencias:

- [ ] La cubeta baja **dentro** de la carcasa superior, sobre las 4 varillas (queda 1.5 mm de luz con la carcasa en todo el contorno). Las bisagras traseras quedan por encima del chaflán trasero de la carcasa.
- [ ] **Techo y LiDAR:** el `lidar_mount` ahora tiene pared perimetral. Colocar los 4 × M4 × 16 desde arriba, por dentro de la pared, **antes** de montar el LD20. La cola del LD20 (la salida del cable) va sobre la muesca de la pared, hacia la izquierda (+y).
- [ ] La tapa abierta del todo cuelga detrás de la caja y no toca la carcasa ni el mástil (verificado de 0° a 220°).

**Mástil y banderín**

- [ ] Enhebrar el banderín en la punta de la varilla de Ø4: el manguito queda a 5 mm de la punta. Fijarlo con una gota de cianoacrilato o un precinto. Si preferís un banderín de tela, se pega o se cose sobre la varilla en el mismo lugar.
- [ ] Meter la varilla en el alojamiento (atrás a la izquierda, 25 mm de profundidad). Para poder sacarla al transportar el robot, no pegarla: una vuelta de cinta en la punta inferior da el ajuste.

**Para llegar a la electrónica** (reemplaza "Para sacar la caja"):

1. Apagar con el interruptor (por el puerto trasero) y desconectar la batería.
2. Desconectar el LD20 de su adaptador y la ficha del HX711; sacar el piso balanza, las 4 tuercas de las varillas y levantar la caja con el techo y el LiDAR puestos.
3. **Jetson y nivel superior:** sacar los 4 tornillos de la carcasa superior, levantarla unos centímetros y desconectar los dos cables CSI de la Jetson antes de sacarla del todo (las cámaras se van con la carcasa).
4. **Batería, Arduino y conversores:** sacar los 4 tornillos de la carcasa inferior, levantarla un poco, desconectar la ficha de la barra de luz y terminar de sacarla.

---

## 8. Cableado (se suma a la sección 8)

### 8.7 Barra de luz (nueva)

| Tira WS2812B | Va a | Notas |
|---|---|---|
| 5 V | Salida del conversor de 5 V (el de la Jetson) | 6 LED × 60 mA = 0.36 A como máximo, en blanco pleno |
| GND | GND común | |
| DIN | Arduino **D7**, con la resistencia de 330 Ω en serie | Del lado del Arduino |

- D7 queda libre en el manual actual (ya se usan D2, D3, D4, D5, D6 y D9).
- Software: librería Adafruit NeoPixel o FastLED, 6 LED en el pin 7. Por ejemplo, blanco tenue al andar y ámbar intermitente al frenar o esperar.
- La ficha JST-SM va entre la tira y el nivel medio, para poder sacar la carcasa sin desoldar.

### 8.8 Cámaras estéreo (nueva; reemplaza las cámaras USB)

| Cámara | Posición | Puerto de la Jetson | Tópico |
|---|---|---|---|
| Izquierda | Frente, y = +42, z = 172 | CAM0 (`sensor-id=0`) | `/camera_left/image_raw` |
| Derecha | Frente, y = −42, z = 172 | CAM1 (`sensor-id=1`) | `/camera_right/image_raw` |

- Separación entre lentes: 84 mm. Altura: 172 mm. Miran derecho adelante, sin inclinación: con 160° no hace falta.
- **Software:** `camera_node` (paquete `usb_camera_driver`) ahora abre cámaras CSI con GStreamer (`nvarguscamerasrc`) cuando `csi_sensor_id` ≥ 0, y `dual_camera.launch.py` ya usa CAM0 y CAM1 a 640 × 480 y 30 fps. Toma el modo de 1640 × 1232 para no recortar el campo de visión. Si una imagen sale invertida, poner `flip_method: 2`. También agregué la marca de tiempo a cada imagen: el sincronizador estéreo la necesita y antes iba en cero. Probar primero con `nvgstcapture-1.0 --sensor-id=0`, como indica Waveshare. **No se probó en la Jetson.**
- **Calibración:** con 160° la imagen es ojo de pez (distorsión < 14.3 % según Waveshare). Calibrar el par estéreo con el modelo fisheye de OpenCV (`cv2.fisheye.stereoCalibrate`) antes de usar profundidad. El `object_tracker` actual supone una imagen de 640 px de ancho: ajustar `center_x` a la resolución que uses.
- Las cámaras no se sincronizan por hardware: el `slop=0.05` del sincronizador se mantiene.

### 8.1 Dónde va cada cosa (agregar)

| Nivel | Qué se agrega |
|---|---|
| Nivel medio, atrás | Interruptor, XT60 y ficha de balanceo, frente al puerto trasero |
| Nivel medio, adelante | Ficha JST-SM de la barra de luz |
| Carcasa inferior | Tira LED y capacitor |
| Carcasa superior, frente | 2 cámaras IMX219-160 en sus `camera_pod`; cables CSI hasta la Jetson |

---

## 9. Puesta en marcha (se suma a la sección 10)

- [ ] **Temperatura con la carcasa cerrada.** Correr la navegación completa durante 20 minutos y mirar `tegrastats` en la Jetson: debe quedar por debajo de 80 °C. Tocar el disipador del TB6600 por las rejillas: si quema, bajar la corriente del driver un escalón o agregar rejillas. La ventilación (rejillas verticales a la altura de la Jetson, del TB6600 y del motor, más el puerto trasero) **no se simuló**.
- [ ] **Sombra del mástil en el LiDAR.** El mástil cruza el plano de escaneo a 155 mm del LD20, en el ángulo 155.6° (medido desde +x hacia +y, o sea atrás a la izquierda) y tapa ~1.5°. Filtrarlo en el driver del LiDAR o en un `laser_filters` (rango angular 154.5° a 156.7°), o el mapa marcará un obstáculo fijo.
- [ ] Barra de luz: encender los 6 LED en blanco y verificar que el difusor reparte la luz sin puntos.

### Qué se verificó por software

| Chequeo | Resultado |
|---|---|
| Interferencias entre las 64 piezas, con los STEP que recibe SolidWorks | Ninguna nueva. Quedan los dos ajustes previstos del manual: piñón en el eje del motor y engranaje en el eje trasero |
| Dirección de −36° a +36° (el tope real es 28°) | La rueda no toca la carcasa inferior; a 28° quedan 10 mm |
| Tapa de 0° a 220° | No toca la carcasa superior ni el mástil. El chequeo detecta el choque si se corre el mástil 10 mm hacia adentro |
| Montaje | Las dos carcasas bajan desde 400 mm sin tocar nada; la caja de carga baja dentro de ellas sin tocar |
| Ruedas traseras | 3.5 mm de luz con la carcasa |
| Cámaras | Sin interferencias. Luz de 6 mm al fondo de la cubeta, 12 mm a la columna de carga, 17 mm a `deck_top`. La carcasa superior baja con las cámaras puestas sin tocar nada, y la caja baja después sin tocarlas |
| Campo de visión de las cámaras | Muestreo de rayos en un campo **estimado** de 128° × 96° (deducido de los 160° en diagonal, suponiendo proyección equidistante): ningún rayo toca el robot. El piso se ve desde ~15 cm delante de la lente |
| Imprimibilidad FDM en PETG (reglas generales de `cad dfm`, no de un taller en particular) | Carcasa inferior boca abajo: ~5.5 cm³ de soporte. Carcasa superior: sin errores. Quedan avisos menores: el borde del chaflán trasero queda filoso (se imprime redondeado) y puentes de 28 mm en las ventanas de luz |
| Medidas compartidas | `chassis.py` falla si las medidas que copia `body_dims.py` dejan de coincidir con la pila de niveles |

**No se verificó:** temperatura interna, rigidez de las carcasas ante golpes, la sombra real del mástil en el escaneo y el campo de visión real de las cámaras (Waveshare publica solo el diagonal). En las esquinas de abajo de la imagen pueden aparecer la nariz o las ruedas: se tapan con una máscara.

---

## 10. Pendientes y advertencias (se suman a la sección 12)

- **Llantas:** el bloqueo del manual sigue igual (agujero de Ø7 contra ejes de Ø8 y M8).
- **Batería:** para cambiarla hay que sacar la caja y las dos carcasas. Por el puerto trasero se llega al interruptor y a las fichas, así que se puede cargar en el lugar con un cargador balanceador, **siempre supervisado y nunca desatendido**; lo más seguro es sacarla y cargarla en una bolsa ignífuga. Pendiente: una tapa de batería.
- **Medidas de las cámaras:** `camera_pod` usa valores provisorios hasta que midas la IMX219-160 (sección 4).
- **Suciedad en las lentes:** quedan al ras y sin protección. Limpiarlas con paño de microfibra. Una tapa transparente recortaría el campo de 160°.
- **GPS:** sigue yendo sobre el techo, por debajo del plano de escaneo o detrás del LiDAR, sin tapar el barrido.
- **Seis ruedas:** el Starship real tiene seis ruedas con suspensión. Acá se mantuvo la mecánica validada de cuatro ruedas con Ackermann; pasar a seis implica rediseñar la tracción.
- **Código CAD:** `cad/body.py`, `cad/body_dims.py`, `cad/body_exports.py`, `cad/cookiebot_view.py` y los cambios en `chassis.py`, `cargo.py` y `export_solidworks.py` están en `~/CookieBot/cad`, que no tiene control de versiones propio.

---

## 11. Generar los archivos de SolidWorks (corrige el README de `solidworks/`)

En Linux:

```bash
cd ~/CookieBot/cad
cad run body_exports.py                                              # carrocería (build123d) -> out/body/*.step
../.venv/bin/python chassis.py                                       # piezas + chequeo de interferencias
../.venv/bin/python export_solidworks.py step --dir ~/cookie-bot/solidworks
```

En Windows, con la macro `ArmarCookieBot.bas` igual que antes:
- Las piezas nuevas de la carrocería se importan solas. `camera_pod` y `REF_imx219_160` son una sola pieza insertada dos veces (y = ±42).
- La macro va a avisar que cambiaron `deck_mid`, `deck_top`, `lidar_mount` y las piezas que cambiaron de color. Contestar **Sí** para reimportarlas: ahora el hash incluye el color.
- Se arman cinco ensamblajes: TrenTrasero, Direccion, Electronica, Carga y **Carroceria**, y con ellos `CookieBot.SLDASM`.
