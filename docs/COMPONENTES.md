# CookieBot v2 — Componentes a comprar

Todo lo que no se imprime: electrónica, ferretería, conectores, consumibles y herramientas. Las piezas impresas y el filamento están en [`IMPRESION_3D.md`](IMPRESION_3D.md).

Antes de imprimir, medí con calibre lo que compraste (sección 3 de [`IMPRESION_3D.md`](IMPRESION_3D.md)): varias piezas dependen de las medidas reales de la celda de carga, el LiDAR, el servo y las cámaras.

---

## 1. Electrónica

| Componente | Cant. | Especificación / notas |
|---|---|---|
| Jetson Nano B01 (4 GB) | 1 | Con disipador |
| Ventilador 5 V, 40 × 10 mm | 1 | **Obligatorio**: la carcasa encierra la Jetson. Se atornilla al disipador |
| Tarjeta microSD | 1 | 64 GB o más, para JetPack 4.6.x |
| WiFi para la Jetson | 1 | Tarjeta M.2 con dos antenas, o adaptador USB (la Jetson Nano no trae WiFi) |
| LiDAR LDROBOT LD20 | 1 | Viene con su adaptador USB y su cable |
| Cámara Waveshare IMX219-160 | 2 | CSI, 160° en diagonal. Par estéreo frontal |
| Cable plano CSI de 15 pines, paso 1 mm, **300 mm** | 2 | El de 16 cm que viene con la cámara no llega a la Jetson |
| Arduino Uno R3 | 1 | Con cable USB-A a USB-B de 30–50 cm |
| Driver de motor paso a paso TB6600 | 1 | |
| Motor NEMA17 | 1 | Eje Ø5 con cara plana; 0.4 N·m o más de par de retención; 1.5–1.7 A |
| Servo MG996R | 1 | Con brazo metálico de 25 dientes y agujero a 20 mm del centro |
| Celda de carga de barra, 5 kg | 1 | Tipo TAL220: 80 × 12.7 × 12.7, 4 cables. La de 10 kg también sirve |
| Módulo HX711 | 1 | El que viene con la celda sirve |
| Batería LiPo 4S (14.8 V) | 1 | ~5000 mAh; tiene que entrar en 140 × 45 × 40 |
| Conversor reductor (step-down) a 5 V, 5 A o más | 1 | Jetson y barra de luz |
| Conversor reductor (step-down) a 6 V, 3 A o más | 1 | Servo |
| Alarma de bajo voltaje para LiPo 4S | 1 | Se conecta a la ficha de balanceo |
| Tira LED WS2812B, 5 V, 10 mm de ancho, 60 LED/m | 6 LED (100 mm) | Barra de luz delantera |
| Resistencia 330 Ω | 1 | En serie con el dato de la tira |
| Capacitor electrolítico 1000 µF × 10 V | 1 | Entre 5 V y GND, en la entrada de la tira |
| Cargador balanceador para LiPo 4S | 1 | Si no tenés uno. Cargar siempre supervisado, idealmente en bolsa ignífuga |
| GPS | 1 | **Opcional.** Va sobre el techo, sin tapar el barrido del LiDAR |

---

## 2. Ruedas

| Componente | Cant. | Notas |
|---|---|---|
| Ruedas Ø65 | 4 | **Pendiente de diseño.** Las llantas de la versión anterior tienen agujero de Ø7 y no montan en el eje trasero (Ø8) ni en los delanteros (M8). Falta rediseñarlas: la trasera con cara plana y prisionero, la delantera con dos rodamientos 608; con carga conviene banda de goma o TPU. Se puede armar y probar todo con las ruedas en el aire |

---

## 3. Ferretería

Tornillos métricos ISO. "Autofrenante" = tuerca con anillo de nylon.

### Transmisión

| Componente | Cant. | Uso |
|---|---|---|
| Rodamiento 608ZZ (8 × 22 × 7) | 2 | Eje trasero (cuerpo y tapa de la caja de engranajes) |
| Rodamiento 625ZZ (5 × 16 × 5) | 2 | Engranaje doble |
| Varilla de acero Ø8 × 205 | 1 | Eje trasero |
| Tornillo M5 × 45 + tuerca autofrenante + 2 arandelas M5 | 1 juego | Eje del engranaje doble |
| Tornillo M3 × 40 + tuerca | 4 | Unen cuerpo y tapa de la caja de engranajes |
| Tornillo M3 × 8 cabeza fresada | 4 | Motor a la tapa |
| Prisionero M3 × 6 + tuerca M3 | 2 | Piñón y engranaje del eje |
| Arandela Ø8 × 1 | 1 | Entre el engranaje del eje y el rodamiento |

### Dirección

| Componente | Cant. | Uso |
|---|---|---|
| Tornillo M4 × 40 + tuerca autofrenante + 2 arandelas M4 | 2 juegos | Pivotes de las manguetas |
| Tornillo hexagonal M8 × 60 rosca completa + tuerca M8 baja + tuerca M8 autofrenante | 2 juegos | Ejes delanteros |
| Tornillo M3 × 20 y M3 × 16 + 2 tuercas autofrenantes + arandelas | 1 juego | Pivotes de la barra de acople |
| Tornillo M3 × 10 | 1 | Bieleta al brazo del servo |
| Tornillo M4 × 12 + tuerca M4 | 4 | Servo al soporte |

### Estructura

| Componente | Cant. | Uso |
|---|---|---|
| Varilla roscada M3 | 1 m | Cortar 4 de 190 mm: atraviesan toda la pila |
| Tuerca M3 + arandela M3 | 8 + 4 | Varillas |
| Tornillo M3 × 12 + tuerca | 12 | Caja de engranajes, viga delantera y soporte del servo a la placa base |
| Separador M2.5 de 6 mm + tornillos | 4 | Jetson |
| Tornillo M3 × 10 + separador de 5 mm | 4 | Arduino |
| Correa con velcro de 20 mm | 2 | Batería |

### Carrocería

| Componente | Cant. | Uso |
|---|---|---|
| Inserto roscado de latón para termofijar, M3 × 5.7 | 8 | 4 en `deck_mid` y 4 en `deck_top` |
| Tornillo M3 × 10 cabeza botón (ISO 7380) | 6 | 4 en la carcasa inferior, 2 atrás en la superior |
| Tornillo M3 × 12 cabeza botón (ISO 7380) | 2 | Costados de la carcasa superior |
| Tornillo autorroscante para plástico M2 × 6 | 8 | Cámaras a los `camera_pod` |
| Varilla de fibra de carbono Ø4 × 300 (maciza o tubo) | 1 | Mástil del banderín |

### Caja de carga

| Componente | Cant. | Uso |
|---|---|---|
| Tornillo M5 × 12 Allen cabeza cilíndrica | 2 | Celda al fondo de la cubeta, desde abajo |
| Tornillo M5 × 16 cabeza fresada | 2 | Piso balanza a la celda, desde arriba |
| (Si tu celda tiene rosca M4: los mismos tornillos en M4, con arandela) | — | |
| Tornillo M3 × 35 + tuerca autofrenante + 2 arandelas M3 | 2 juegos | Bisagras de la tapa |
| Tornillo autorroscante M3 × 12 | 4 | Techo a la cubeta |
| Tornillo M4 × 16 + tuerca M4 | 4 | `lidar_mount` al techo |
| Tornillo autorroscante M3 × 10 | 3 | LD20 a `lidar_mount` |
| Imán de neodimio de disco 8 × 3 | 4 | Cierre de la tapa |

---

## 4. Conectores y cables

| Uso | Conector | Cable |
|---|---|---|
| Batería al vehículo | XT60 hembra del lado del vehículo (verificar la ficha de tu LiPo) | 18 AWG rojo y negro |
| Fusible | Portafusible en línea tipo auto (ATO) + fusible de 10 A | 18 AWG |
| Interruptor | 10 A o más | 18 AWG |
| Distribución de + y GND | 2 WAGO 221 de 5 vías, o bornera | 18 AWG |
| TB6600 | Borneras del driver, con punteras | 18 AWG potencia, 22–24 AWG señales |
| Conversores | Borneras o pads del módulo | 18 AWG |
| Jetson | Ficha barrel 5.5 × 2.1, centro positivo, + jumper en J48 | 18 AWG |
| Servo | Ficha de 3 pines de 2.54 mm | 22 AWG |
| Arduino | Dupont macho, o shield de borneras para Uno (aguanta mejor la vibración) | 22–24 AWG |
| HX711 al Arduino | Ficha Dupont o JST-XH de 4 pines, para poder sacar la caja | 24 AWG, 4 hilos, ~40 cm |
| Barra de luz | Ficha JST-SM de 3 pines (macho + hembra), para poder sacar la carcasa | 22–24 AWG, 3 hilos, ~30 cm + ~15 cm |
| LD20 a Jetson | Cable y adaptador del LD20 (si no llega: alargador del mismo conector) | — |
| Varios | Punteras, termocontraíble, precintos, cinta doble faz espumosa | — |

---

## 5. Consumibles

- Adhesivo epoxi de 5 minutos o cianoacrilato: imanes, difusor, `camera_pod` y banderín.
- Grasa de litio o PTFE para los engranajes.
- Estaño.
- Alcohol isopropílico (limpiar la cama de la impresora).

---

## 6. Herramientas

- Impresora 3D FDM con cama de 220 × 220 o más y 200 mm de alto.
- Multímetro (**obligatorio** antes de conectar la Jetson y el servo).
- Calibre.
- Soldador, con punta para insertos roscados si podés conseguirla.
- Crimpeadora para Dupont y punteras, pelacables.
- Llaves Allen M3/M4/M5, llave de 13 mm (M8) y de 7 mm (M4).
- Mechas de 2.5, 3.2, 3.4, 4.2, 5.2, 5.5 y 8.0 mm, para repasar agujeros a mano.
- Lija al agua 220 y lima plana chica.
- Sierra para metales (varillas M3 y eje de Ø8).
- Morsa (para presionar los rodamientos).
- Un peso conocido de 1–2 kg para calibrar la balanza (un paquete de 1 kg de harina o azúcar sirve).
