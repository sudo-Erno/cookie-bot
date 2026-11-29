# CookieBot v2 — Guía de armado completa

Armado del CookieBot v2 de punta a punta: mecánica, electrónica, carrocería, caja de carga, cableado y puesta en marcha. Reemplaza al manual anterior junto con [`CORRECTIVO_INSTRUCTIVO_ARMADO.md`](CORRECTIVO_INSTRUCTIVO_ARMADO.md): acá está todo en un solo lugar y en orden.

Antes de empezar:
1. Comprar lo de [`COMPONENTES.md`](COMPONENTES.md).
2. Imprimir y post-procesar las piezas según [`IMPRESION_3D.md`](IMPRESION_3D.md) (incluye insertos, tuercas cautivas y rodamientos).

**Estado:** diseño verificado por software (sin interferencias, dirección de −36° a +36°, tapa de 0° a 220°, carcasas y caja bajan sin tocar nada). Todavía no se armó ni se probó un robot real.

> **Bloqueo conocido: ruedas.** Las llantas todavía no están diseñadas para los ejes de Ø8 (trasero) y M8 (delanteros). Se puede armar y probar todo con las ruedas en el aire.

Sistema de coordenadas: x hacia adelante, y hacia la izquierda, z hacia arriba, en mm. Origen en el piso, debajo del centro del eje trasero. "Izquierda" es vista desde atrás del robot.

| Frente | Atrás |
|---|---|
| ![Frente](img/cookiebot_v2_frente.png) | ![Atrás](img/cookiebot_v2_atras.png) |

---

## Índice

1. [Cómo está organizado](#1-cómo-está-organizado)
2. [Caja de engranajes](#2-caja-de-engranajes)
3. [Placa base](#3-placa-base)
4. [Dirección](#4-dirección)
5. [Niveles y electrónica](#5-niveles-y-electrónica)
6. [Cableado](#6-cableado)
7. [Carrocería](#7-carrocería)
8. [Caja de carga, LiDAR y mástil](#8-caja-de-carga-lidar-y-mástil)
9. [Puesta en marcha y pruebas](#9-puesta-en-marcha-y-pruebas)
10. [Desarmar para llegar a la electrónica](#10-desarmar-para-llegar-a-la-electrónica)
11. [Uso con carga](#11-uso-con-carga)
12. [Pendientes y advertencias](#12-pendientes-y-advertencias)

---

## 1. Cómo está organizado

```
 z 367 ─┐   LD20 en su pedestal (plano de escaneo a z 358)
 z 315 ─┤   techo fijo delantero │ tapa con bisagra trasera      ┐
        │        CAJA DE CARGA (171 × 131 × 90 útil)            │ carcasa
 z 221 ─┤   piso balanza (sobre celda de carga de 5 kg)          │ superior
 z 190 ─┤   fondo de la caja                                     │ (blanca)
 z 172 ─┤   cámaras estéreo IMX219-160 (al frente, y = ±42)      │
 z 143 ─┤   NIVEL SUPERIOR: Jetson Nano + ventilador, adaptador LD20 ┘
 z 120 ─┤   ── unión de carcasas ──                              ┐ carcasa
 z 100 ─┤   barra de luz (nariz)                                 │ inferior
 z 94  ─┤   NIVEL MEDIO: batería, Arduino, conversores, fusible, interruptor │ (negra)
 z 17  ─┤   PLACA BASE: caja de engranajes + NEMA17, TB6600, servo y dirección ┘
 z 12  ─┘   despeje al piso
```

| Dato | Valor |
|---|---|
| Distancia entre ejes / trocha | 170 / 180 |
| Largo × ancho × alto | ~257 × 205 × 367 hasta el LiDAR; 571 hasta la punta del mástil |
| Peso vacío | ~3.7 kg (estimado) |
| Carga máxima | 5 kg (la balanza avisa si se supera) |
| Velocidad máxima | ~0.40 m/s |
| Transmisión | Engranajes rectos módulo 1.25: 17 → 40, 19 → 31. Reducción 3.84 : 1 |
| Dirección | Ackermann con servo MG996R, ±28° en la rueda interior |
| Batería | LiPo 4S, ~1.5–2 h con 5000 mAh |

**Estructura:** cuatro varillas roscadas M3 atraviesan toda la pila (placa base, columnas bajas, nivel medio, columnas altas, nivel superior, columnas de carga y fondo de la caja). Al apretar las tuercas dentro de la caja, todo queda comprimido como un sándwich. Las dos carcasas bajan desde arriba y se atornillan a insertos en los niveles.

**Orden de armado:** mecánica de abajo → niveles con la electrónica → **todo el cableado** → carcasas → caja de carga. Con las carcasas puestas no se llega a la electrónica, así que el cableado se hace y se prueba antes.

<details>
<summary>Esquemas de la mecánica interna</summary>

| Caja de engranajes | Engranajes (vista lateral) |
|---|---|
| ![Caja de engranajes](img/esquema_caja_engranajes.png) | ![Engranajes](img/esquema_engranajes_lateral.png) |

| Placa base y dirección | Placa base en planta |
|---|---|
| ![Placa base](img/esquema_base_iso.png) | ![Planta](img/esquema_base_planta.png) |

| Niveles | Caja de carga |
|---|---|
| ![Niveles](img/esquema_niveles.png) | ![Caja de carga](img/esquema_caja_carga.png) |

Vistas de desarrollo, sin carrocería ni colores finales. La geometría vigente es la de los STL y STEP.
</details>

---

## 2. Caja de engranajes

Dos etapas de reducción: el piñón del motor (17 dientes) mueve el engranaje grande (40); ese engranaje es una sola pieza con un piñón de 19, que mueve el engranaje del eje trasero (31). El eje gira 3.84 veces más lento que el motor, con 3.84 veces más par.

- [ ] Presionar un rodamiento 608 en `housing_body` (desde adentro) y otro en `housing_cover` (desde afuera).
- [ ] Presionar los dos 625 en los extremos de `compound_gear_40T_19T`.
- [ ] Atornillar el NEMA17 a la tapa con los 4 M3 × 8 fresados. Las cabezas van del lado interior y deben quedar al ras: el engranaje grande pasa justo por encima.
- [ ] Colocar `motor_pinion_17T` en el eje del motor, con los dientes pegados a la tapa. Alinear el prisionero con la cara plana y apretar.
- [ ] Limar una cara plana de ~0.5 mm de profundidad y ~12 mm de largo en el centro de la varilla de Ø8 × 205.
- [ ] Pasar la varilla por el rodamiento del cuerpo y enhebrar la arandela de 1 mm y `axle_gear_31T`. Alinear el prisionero con la cara plana y apretar.
- [ ] Una arandela M5 contra la pared del cuerpo, después el engranaje doble (piñón chico hacia el cuerpo), después la otra arandela.
- [ ] Cerrar con la tapa. Pasar el M5 × 45 por el engranaje doble y ajustar la autofrenante **sin frenar el giro**.
- [ ] Colocar los 4 M3 × 40 con sus tuercas en los alojamientos hexagonales.
- [ ] Girar el eje a mano: debe dar vueltas completas sin puntos duros. Engrasar los dientes.

---

## 3. Placa base

- [ ] Tuercas M3 en los alojamientos hexagonales de la cara inferior de `base_plate` (si no se colocaron en el post-proceso).
- [ ] Caja de engranajes atornillada por sus 4 orejas con M3 × 12. El engranaje del eje asoma por la ranura de la placa.
- [ ] TB6600 de canto en el lado izquierdo (agujeros de Ø4.5 a 87 mm).

---

## 4. Dirección

Cada rueda delantera gira alrededor de un tornillo vertical M4 (el pivote). La mangueta abraza el extremo de la viga por arriba y por abajo y lleva el eje de la rueda. Los brazos de las manguetas apuntan al centro del eje trasero: en curva la rueda interior gira más que la exterior (Ackermann, error menor a 1.4°).

- [ ] Un tornillo M8 × 60 en cada mangueta: la cabeza en su alojamiento y la tuerca baja del otro lado.
- [ ] `front_beam` a la placa con 4 × M3 × 12.
- [ ] `knuckle_L` y `knuckle_R` en la viga con el M4 × 40, una arandela arriba y otra abajo. Deben girar libres y sin juego.
- [ ] `servo_mount` a la placa (4 × M3 × 12) y el servo al soporte (4 × M4 × 12, en las tuercas de las ranuras). El eje de salida va hacia adelante-centro.
- [ ] `tie_rod` (barra de acople): M3 × 16 en la mangueta derecha y M3 × 20 en la izquierda, con autofrenantes.
- [ ] `drag_link` (bieleta) sobre la barra, en el pivote izquierdo, con arandela.
- [ ] **El brazo del servo todavía no.** Se coloca en la puesta en marcha (sección 9.1), con el servo centrado eléctricamente.

---

## 5. Niveles y electrónica

- [ ] Verificar que los 8 insertos estén colocados en `deck_mid` y `deck_top` ([`IMPRESION_3D.md`](IMPRESION_3D.md), sección 6).
- [ ] Cortar las 4 varillas M3 a 190 mm.
- [ ] Pasarlas desde abajo de la placa base, con la tuerca en el alojamiento.
- [ ] Enhebrar las 4 `column_lower` y `deck_mid`. Los bloques de los insertos van **hacia abajo**: dos sobre el borde trasero (y = ±30) y uno en cada costado (x = 50).

**Nivel medio**

- [ ] Arduino con 4 × M3 × 10 y separadores de 5 mm.
- [ ] Batería con las dos correas de velcro por las ranuras.
- [ ] Conversores de 5 V y 6 V, fusible y WAGO en la grilla de agujeros M3 (x 60–110, y −60 a −20).
- [ ] **Interruptor, XT60 y ficha de balanceo frente al puerto trasero.** La carcasa tapa el nivel medio: estas tres cosas tienen que quedar al alcance del puerto trasero (ovalado de 56 × 20, centrado, z 95 a 115). Fijarlas con cinta doble faz espumosa o precintos en la zona libre entre x −45 y −22, y −10 a +55 (detrás de la batería y a la izquierda del Arduino). Si hace falta, alargar los cables del interruptor.

**Nivel superior**

- [ ] Las 4 `column_upper` y `deck_top` (bloques hacia abajo, igual que `deck_mid`).
- [ ] Separadores M2.5 de 6 mm y la Jetson, con los puertos hacia la derecha (−y).
- [ ] Ventilador de 40 × 10 atornillado al disipador de la Jetson (**obligatorio**).
- [ ] Adaptador USB del LD20 en la fila de agujeros delantera izquierda (x 90–100, y +60), con precinto o tornillo M3.
- [ ] Las 4 `column_cargo`.

**No montar las carcasas ni la caja hasta terminar y probar el cableado (sección 6).**

---

## 6. Cableado

Trabajar **siempre con la batería desconectada**. Conectar en este orden y verificar cada etapa antes de seguir. Los largos son aproximados: medir sobre el robot antes de cortar.

Pasos de cables entre niveles:
- Placa base ↔ nivel medio: ranura de 40 × 14 en `deck_mid`.
- Nivel medio ↔ nivel superior: ranura de 9 × 34 en `deck_top`.
- Nivel superior ↔ caja: el HX711 sale por el agujero de Ø8 del fondo de la cubeta; el LD20 por el conducto de la esquina delantera izquierda.

### 6.1 Esquema general

```
                                   ┌──────────── CAJA ─────────────┐
                                   │ celda 5 kg ── HX711           │
                                   └───────────────│───────────────┘
                                          4 hilos: 5V GND DT SCK
 LD20 ──(conducto)── adaptador USB ──┐             │
 cámara izq ── CSI ──► CAM0          │ USB         │
 cámara der ── CSI ──► CAM1   ┌──────┴──────┐  USB ┌┴──────────────┐
  conversor 5 V ── barrel ──► │ Jetson Nano │ ───► │  Arduino Uno  │
                              └─────────────┘      └┬──┬──┬──┬──┬──┬┘
                                                   D2 D3 D4 D9 D5/D6 D7
                                                    │  │  │  │   │    └─► tira WS2812B (330 Ω)
                                                    │  │  │  │   └─────► HX711 DT / SCK
                                         PUL DIR ENA│  │  │  └─────────► servo (señal)
                                                    ▼  ▼  ▼
                              batería ──► TB6600 ──► NEMA17
                              conversor 6 V ─────────► servo (+)
                              conversor 5 V ─────────► tira WS2812B (+)
```

### 6.2 Potencia

```
Batería LiPo 4S (14.8 V)
   │
   ├── ficha de balanceo ──► alarma de bajo voltaje
   │
   (+) ──► fusible 10 A ──► interruptor ──┬──► TB6600 VCC
                                          ├──► conversor 5 V / 5 A ──► Jetson (barrel) + tira LED
                                          └──► conversor 6 V / 3 A ──► servo MG996R (rojo)
   (−) ───────────────────────────────────┴──► GND común de todo
```

| De | A | Cable | Largo |
|---|---|---|---|
| XT60 (+) | Portafusible | 18 AWG rojo | 10 cm |
| Portafusible | Interruptor | 18 AWG rojo | 10 cm |
| Interruptor | WAGO "+" | 18 AWG rojo | 10 cm |
| XT60 (−) | WAGO "GND" | 18 AWG negro | 15 cm |
| WAGO + / GND | Entrada del conversor de 5 V | 18 AWG | 10 cm |
| WAGO + / GND | Entrada del conversor de 6 V | 18 AWG | 10 cm |
| WAGO + / GND | TB6600 VCC / GND (baja por la ranura) | 18 AWG | 25 cm |
| Conversor de 5 V | Barrel de la Jetson (sube por la ranura) | 18 AWG | 25 cm |

Todas las masas van unidas: batería, TB6600, conversores, Arduino, servo, HX711 y tira LED. Sin masa común las señales de control no funcionan.

- [ ] Cablear según la tabla, con punteras en las borneras y termocontraíble en las soldaduras.
- [ ] Multímetro en continuidad: **no** debe haber continuidad entre + y GND.
- [ ] **Sin nada conectado a la salida de los conversores**, conectar la batería, encender y ajustar los presets: **5.1 V** en el de 5 V y **6.0 V** en el de 6 V. Apagar.
- [ ] Conectar la alarma a la ficha de balanceo.

### 6.3 Motor y TB6600

| Borne TB6600 | Va a |
|---|---|
| VCC / GND | + / − de la batería (después del interruptor) |
| A+, A− | Una bobina del NEMA17 |
| B+, B− | La otra bobina |
| PUL+ | Arduino D2 |
| DIR+ | Arduino D3 |
| ENA+ | Arduino D4 |
| PUL−, DIR−, ENA− | Arduino GND (puenteados) |

- [ ] Identificar las bobinas: dos cables con continuidad entre sí son una bobina.
- [ ] Llaves del driver: 16 micropasos y la corriente de tu motor (1.5–1.7 A). En el modelo más común, 16 micropasos y 1.5 A es S1 OFF, S2 OFF, S3 ON, S4 ON, S5 ON, S6 OFF; confirmar con la tabla impresa en el driver.
- [ ] **ENA:** en la mayoría de los TB6600, ENA+ en alto *deshabilita* el driver. Los programas dejan D4 en LOW. Si el motor queda sin fuerza, invertir la lógica.

**Nunca conectar ni desconectar el motor con el driver alimentado: quema el TB6600.**

### 6.4 Servo

El cable del MG996R (~30 cm) llega al nivel medio. Armar ahí una ficha de 3 pines:

| Cable del servo | Va a |
|---|---|
| Rojo (+) | Salida del conversor de 6 V |
| Marrón o negro (−) | GND común |
| Naranja o amarillo (señal) | Arduino D9 |

**No alimentar el servo desde el 5 V del Arduino:** pide más de 2 A y reinicia la placa.

### 6.5 Celda de carga y HX711

Se cablea al montar la caja (sección 8), pero el cable hasta el Arduino se deja preparado ahora.

| Cable de la celda | Borne del HX711 |
|---|---|
| Rojo | E+ |
| Negro | E− |
| Blanco | A− |
| Verde | A+ |

| HX711 | Arduino | Largo |
|---|---|---|
| VCC | 5V | 40 cm |
| GND | GND | 40 cm |
| DT (DOUT) | D5 | 40 cm |
| SCK | D6 | 40 cm |

- [ ] Del Arduino al nivel superior, por la ranura de 9 × 34: cable de 4 hilos terminado en la ficha de 4 pines **justo debajo de la caja** (sobre el nivel superior). Así la caja se saca sin desoldar.
- [ ] Si los colores de tu celda son otros, o si al cargar peso la lectura baja en vez de subir, intercambiar A+ con A−.

### 6.6 Barra de luz

| Tira WS2812B | Va a | Notas |
|---|---|---|
| 5 V | Salida del conversor de 5 V | 6 LED × 60 mA = 0.36 A como máximo |
| GND | GND común | |
| DIN | Arduino **D7**, con la resistencia de 330 Ω en serie | Resistencia del lado del Arduino |

- [ ] Dejar en el nivel medio un cable de 3 hilos de ~30 cm con la ficha JST-SM **hembra**, llevado hacia el frente. La tira (con la ficha macho) se arma en la sección 7.

### 6.7 Jetson, USB, LiDAR y cámaras

| Conexión | Detalle |
|---|---|
| Alimentación | Conversor de 5 V a la ficha barrel + jumper en J48 |
| Arduino | Cable USB: alimentación y serie a 115200 |
| LD20 | Cable del LD20 → conducto de la cubeta → adaptador USB en el nivel superior → USB de la Jetson |
| Cámaras | Cables CSI de 300 mm: izquierda (+y) → **CAM0**, derecha → **CAM1**. Se conectan al montar la carcasa superior (sección 7) |
| WiFi | Tarjeta M.2 o adaptador USB |
| GPS (opcional) | USB, o UART: TX del GPS al pin 10, RX al pin 8, GND al pin 6, VCC al pin 1 (3.3 V) |

- [ ] Verificar otra vez 5.1 V en la salida del conversor de 5 V, con centro positivo en la ficha barrel.
- [ ] Jumper en J48 y barrel en la Jetson.
- [ ] USB de la Jetson al Arduino.
- [ ] Ordenar los cables con precintos, dejando holgura donde se separan los niveles.

### 6.8 Pines del Arduino

| Pin | Uso |
|---|---|
| D2 | TB6600 PUL+ |
| D3 | TB6600 DIR+ |
| D4 | TB6600 ENA+ |
| D5 | HX711 DT |
| D6 | HX711 SCK |
| D7 | Tira WS2812B DIN (con 330 Ω) |
| D9 | Señal del servo |
| 5V | HX711 VCC |
| GND | TB6600 PUL−/DIR−/ENA−, HX711, GND común |
| USB | Jetson |

- [ ] **Probar motor y servo ahora** (sección 9.1), antes de cerrar con las carcasas.

---

## 7. Carrocería

Las carcasas bajan desde arriba sobre la pila de niveles, con la caja de carga todavía sin montar. Se verificó que pasan sin tocar nada.

### 7.1 Barra de luz

- [ ] Pegar `light_diffuser` desde adentro de `shell_lower`: las tres lengüetas en las tres ventanas de la nariz, al ras por fuera. Epoxi o cianoacrilato en el ala, no en las lengüetas.
- [ ] Pegar la tira de 6 LED sobre la cara interna del difusor, con los LED hacia afuera y la flecha de datos apuntando hacia el lado del cable.
- [ ] Soldar a la entrada de la tira el capacitor de 1000 µF entre 5 V y GND (**respetar la polaridad**) y 3 hilos de ~15 cm con la ficha JST-SM **macho**.

### 7.2 Carcasa inferior (negra)

- [ ] Bajarla desde arriba con la nariz hacia adelante. Las muescas en U de los costados calzan sobre el eje trasero.
- [ ] Antes de que llegue abajo, conectar la ficha JST-SM de la barra de luz.
- [ ] Alinear los 4 agujeros (2 atrás, 1 en cada costado) con los insertos de `deck_mid` y colocar **4 × M3 × 10** cabeza botón. Apretar a mano, sin forzar.
- [ ] Girar la dirección a tope hacia los dos lados: las ruedas delanteras quedan a ~10 mm de la carcasa.
- [ ] Mirar por el puerto trasero: el interruptor y las fichas de carga se ven y se alcanzan con los dedos.

### 7.3 Cámaras

- [ ] Pegar cada `camera_pod` desde adentro de `shell_upper`, en las dos ventanas del frente: la lengüeta queda al ras por fuera y el ala apoya contra la pared. Epoxi en el ala.
- [ ] Conectar un cable CSI de 300 mm a cada cámara, con los contactos según la ficha de Waveshare.
- [ ] Atornillar cada cámara a los 4 postes de su pod con 4 × M2 × 6 autorroscantes, con la lente metida en el agujero del pod: el frente de la lente queda al ras de la carcasa. Cámara **izquierda** (+y) = `camera_left`, **derecha** = `camera_right`.
- [ ] No tocar ni enfocar las lentes después de calibrar.

### 7.4 Carcasa superior (blanca)

- [ ] Antes de bajarla, conectar los dos cables CSI a la Jetson: **izquierda → CAM0, derecha → CAM1**, con el lado metálico del cable hacia el disipador. Los 300 mm dejan ~10 cm de juego.
- [ ] Bajarla hasta que apoye sobre la inferior, con el chaflán hacia atrás y el alojamiento del mástil a la izquierda. Guiar los cables CSI por encima de `deck_top`, lejos del disipador y sin doblarlos en ángulo vivo.
- [ ] Tornillos en los insertos de `deck_top`: **2 × M3 × 10 atrás** y **2 × M3 × 12 a los costados**. Los laterales tienen que ser de 12: la pared está más lejos del inserto.

---

## 8. Caja de carga, LiDAR y mástil

El orden importa: las tuercas de las varillas quedan dentro de la caja, debajo del piso balanza.

### 8.1 Imanes

- [ ] Apoyar los imanes de la tapa sobre los de la cubeta para ver qué cara atrae. Marcar con fibra la cara que va hacia afuera en cada uno.
- [ ] Pegar 2 imanes en los bosses delanteros de `cargo_tub` y 2 en la cara de abajo de `cargo_lid`, al ras. Dejar secar.

### 8.2 Cubeta

- [ ] Bajar la cubeta **dentro** de la carcasa superior, sobre las 4 varillas, hasta que apoye en las columnas de carga (queda 1.5 mm de luz con la carcasa en todo el contorno). Las bisagras traseras quedan por encima del chaflán de la carcasa.
- [ ] Desde adentro, arandela y tuerca en cada varilla. Apretar en cruz: ahora todo el robot queda comprimido.

### 8.3 Celda de carga

- [ ] El **extremo fijo** de la celda es el de los cables: va **hacia atrás** (x ≈ 5 a 32), atornillado al boss del fondo de la cubeta. El **extremo libre** (adelante, x ≈ 58 a 85) sostiene el piso.
- [ ] La flecha grabada en la celda apunta **hacia abajo**.
- [ ] Atornillar el extremo fijo con 2 × M5 × 12 **desde abajo de la cubeta** (las cabezas entran en los rebajes). El tornillo no debe pasar al otro lado de la celda y tocar la parte que flexa.
- [ ] HX711 con cinta doble faz sobre el fondo de la cubeta, a la derecha de la celda (x 20 a 54, y −40 a −19).
- [ ] Soldar los 4 cables de la celda al HX711 (sección 6.5), con termocontraíble.
- [ ] Cable de 4 hilos del HX711 hacia abajo, por el agujero de Ø8 adelante a la derecha de la celda, hasta la ficha de 4 pines.

### 8.4 Piso balanza

- [ ] Apoyar `cargo_floor` sobre el extremo libre de la celda (su boss calza sobre la barra) y atornillar con 2 × M5 × 16 fresados desde arriba.
- [ ] **Comprobar que flota:** con una linterna, debe quedar 1.5 mm de luz contra paredes, postes, bosses y conducto en todo el contorno. Si toca en algún lado, la balanza mide mal.
- [ ] Apretar una esquina con el dedo: el piso baja un poco y apoya sobre un tope antes de forzar la celda. Al soltar, vuelve.

### 8.5 Tapa

- [ ] Encajar los nudillos de la tapa a cada lado de los nudillos de la cubeta.
- [ ] Pasar el M3 × 35 con una arandela en cada punta y cerrar con la autofrenante, **sin apretar**: la tapa tiene que caer sola.
- [ ] Cerrarla: los labios laterales calzan dentro de las paredes y los imanes la retienen.
- [ ] Abrirla del todo: cuelga detrás de la caja sin tocar la carcasa ni el mástil.

### 8.6 Techo y LiDAR

- [ ] `lidar_mount` a `cargo_roof` con 4 × M4 × 16, colocados desde arriba por dentro de la pared del pedestal **antes** de montar el LD20. Las tuercas quedan abajo.
- [ ] LD20 sobre los tres postes con 3 × M3 × 10 autorroscantes. La cola (salida del cable) va sobre la muesca de la pared, hacia la izquierda (+y).
- [ ] Pasar el cable del LD20 por el agujero del soporte, el del techo y el conducto de la esquina delantera izquierda de la cubeta, hasta salir por debajo. Conectarlo al adaptador USB (si no llega: alargador del mismo conector).
- [ ] Techo a la cubeta con 4 autorroscantes M3 × 12 (dos en las esquinas delanteras y dos en los bosses laterales).

### 8.7 Mástil y banderín

- [ ] Enhebrar `flag_pennant` en la punta de la varilla de Ø4: el manguito queda a 5 mm de la punta. Fijarlo con una gota de cianoacrilato o un precinto.
- [ ] Meter la varilla en el alojamiento (atrás a la izquierda, 25 mm de profundidad). No pegarla: una vuelta de cinta en la punta inferior da el ajuste y permite sacarla para transportar el robot.

---

## 9. Puesta en marcha y pruebas

Con el robot levantado y las ruedas en el aire. Los programas de prueba están en [`../firmware/`](../firmware/) (IDE de Arduino).

| Programa | Para qué |
|---|---|
| [`prueba_motor_servo.ino`](../firmware/prueba_motor_servo/prueba_motor_servo.ino) | Servo y motor. Comandos `c`, `i`, `d`, `a`, `r` |
| [`celda_carga.ino`](../firmware/celda_carga/celda_carga.ino) | Leer y calibrar la balanza. Necesita la librería **HX711 de Bogdan Necula** |

### 9.1 Motor y dirección (antes de las carcasas)

- [ ] Cargar `prueba_motor_servo.ino`.
- [ ] Encender sin la Jetson. Medir 5.1 V y 6.0 V en los conversores, ya con carga.
- [ ] Mandar `c` desde el monitor serie (115200): el servo va a 90°. **Recién ahora colocar el brazo del servo** apuntando hacia adelante, con las ruedas rectas, y atornillar la bieleta al agujero a 20 mm con el M3 × 10.
- [ ] Mandar `i` y `d` y mirar cada rueda interior: debe girar ~28° sin que el servo zumbe ni fuerce. Si fuerza, acercar `SERVO_MIN`/`SERVO_MAX` a 90; si el lado está invertido, intercambiarlos. Anotar los límites finales.
- [ ] Mandar `a` y `r`: el motor da una vuelta en cada sentido sin golpeteo. Si gira al revés, invertir A+ con A− **con el driver apagado**.
- [ ] Subir la velocidad de a poco. Si el motor zumba y no gira, bajar la aceleración o subir un escalón la corriente del TB6600.

### 9.2 Balanza (con la caja montada)

- [ ] Cargar `celda_carga.ino` y abrir el monitor serie (115200, "Nueva línea").
- [ ] Caja vacía y tapa cerrada: mandar `t` (tara). Debe leer ~0 g, ±5 g.
- [ ] Peso conocido **en el centro del piso**: mandar `k <gramos>` (por ejemplo `k 1000`). Copiar el factor que imprime en la variable `factor` del programa y volver a cargarlo.
- [ ] El mismo peso en cada esquina debe leer igual, ±3 %. Si una esquina lee mucho menos, el piso toca algo de ese lado: revisar la luz de 1.5 mm.
- [ ] Con ~5 kg debe leer sin apoyar en los topes, y marcar `SOBRECARGA` por encima.

### 9.3 Barra de luz

- [ ] Con la librería Adafruit NeoPixel o FastLED (6 LED en el pin 7), encender los 6 LED en blanco: el difusor debe repartir la luz sin puntos.

### 9.4 Sistema completo

- [ ] La Jetson arranca con la fuente de 5 V y no se reinicia cuando el motor y el servo se mueven a la vez.
- [ ] Cámaras: probar cada una con `nvgstcapture-1.0 --sensor-id=0` y `--sensor-id=1`. Si una imagen sale invertida, usar `flip_method: 2` en el launch.
- [ ] LD20 en RViz: con la tapa cerrada nada del robot corta el plano de escaneo. Con la tapa abierta entre ~25° y ~155° tapa el sector trasero (el robot no debería moverse así); abierta del todo ya no tapa.
- [ ] **Sombra del mástil:** el mástil cruza el plano de escaneo a 155 mm del LD20, en el ángulo 155.6° (desde +x hacia +y) y tapa ~1.5°. Filtrar el rango 154.5° a 156.7° o el mapa marca un obstáculo fijo.
- [ ] **Temperatura con la carcasa cerrada:** correr la navegación 20 minutos y mirar `tegrastats`: la Jetson debe quedar por debajo de 80 °C. Tocar el disipador del TB6600 por las rejillas: si quema, bajar la corriente un escalón. La ventilación no se simuló.
- [ ] **Calibrar el par estéreo** con el modelo fisheye de OpenCV (`cv2.fisheye.stereoCalibrate`): con 160° la imagen es ojo de pez.
- [ ] En el piso, una vez resueltas las ruedas: primero vacío, después con 1, 3 y 5 kg, en plano y en rampa suave. Si el motor pierde pasos con 5 kg, bajar la aceleración.

---

## 10. Desarmar para llegar a la electrónica

1. Apagar con el interruptor (por el puerto trasero) y desconectar la batería.
2. Desconectar el LD20 de su adaptador y la ficha del HX711. Sacar el piso balanza (2 tornillos) y las 4 tuercas de las varillas, y levantar la caja con el techo y el LiDAR puestos.
3. **Jetson y nivel superior:** sacar los 4 tornillos de la carcasa superior, levantarla unos centímetros y desconectar los dos cables CSI de la Jetson antes de sacarla del todo (las cámaras se van con la carcasa).
4. **Batería, Arduino y conversores:** sacar los 4 tornillos de la carcasa inferior, levantarla un poco, desconectar la ficha de la barra de luz y terminar de sacarla.

Para cargar la batería sin desarmar: por el puerto trasero se llega al interruptor y a las fichas, así que se puede cargar en el lugar con un cargador balanceador, **siempre supervisado y nunca desatendido**. Lo más seguro es sacarla y cargarla en una bolsa ignífuga.

---

## 11. Uso con carga

- **Máximo 5 kg.** Más peso puede deformar la celda para siempre.
- **Lo pesado, abajo y al centro.** El centro de gravedad cargado queda alto (z ≈ 203): con 5 kg mal acomodados el robot vuelca de costado a ~20°.
- **Nada de pendientes laterales de más de 10° con carga**, ni subir cordones de costado.
- **Cuñar con espuma** lo que pueda deslizarse: un objeto que golpea la pared en una frenada también mueve la lectura del peso.
- **Tara** con la caja vacía al empezar cada jornada.

---

## 12. Pendientes y advertencias

- **Ruedas (bloqueo):** falta diseñarlas para los ejes de Ø8 y M8 (ver [`COMPONENTES.md`](COMPONENTES.md), sección 2).
- **Medidas de las cámaras:** `camera_pod` usa valores provisorios hasta medir la IMX219-160.
- **Firmware definitivo:** los programas de `firmware/` son de prueba. A 0.40 m/s hacen falta ~24 000 pulsos/s, que un Uno solo logra con pulsos por timer (Timer2 en modo CTC; el Timer1 lo usa la librería `Servo`). Falta también el protocolo serie con la Jetson y el control de la barra de luz.
- **Batería:** para cambiarla hay que sacar la caja y las dos carcasas. Pendiente: una tapa de batería.
- **Lentes de las cámaras:** quedan al ras y sin protección; limpiarlas con microfibra.
- **Eje trasero rígido:** sin diferencial, las ruedas traseras patinan un poco en curva.
- **Motor:** los cálculos suponen ~0.4 N·m de retención. Con un NEMA17 más chico, la carga máxima baja en proporción.
- **Código CAD:** los scripts que generan las piezas están en `~/CookieBot/cad`, fuera de este repo.
