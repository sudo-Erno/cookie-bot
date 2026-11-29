# CookieBot v2 — Guía de impresión 3D

Cómo imprimir todas las piezas del CookieBot v2 (carrocería estilo Starship). Hay **27 archivos y 37 piezas**, repartidas en 17 placas de impresión.

Después de imprimir: [`ARMADO.md`](ARMADO.md). Antes de imprimir, comprar lo que falta: [`COMPONENTES.md`](COMPONENTES.md).

**Estado:** diseño verificado por software (sólidos válidos, sin interferencias, chequeo de imprimibilidad FDM). Todavía no se imprimió ninguna pieza.

---

## 1. Archivos

- **STL para el slicer:** [`../stl/`](../stl/), uno por pieza.
- **STEP (por si tu slicer los acepta o querés modificar algo):** [`../solidworks/step/`](../solidworks/step/). Los que empiezan con `REF_` son componentes comprados (motor, Jetson, rodamientos…): **no se imprimen**.

Los STL están exportados **en la posición que ocupan en el robot**, no en la de impresión. En el slicer hay que acostar cada pieza como indica la tabla de la sección 5 (en PrusaSlicer, OrcaSlicer y Cura: herramienta "Colocar sobre la cara").

Los archivos `column_*_x4.stl` tienen **una sola columna**: imprimir 4 de cada uno.

---

## 2. Impresora y material

| Dato | Valor |
|---|---|
| Impresora de referencia | Ender 3 Pro: cama de 220 × 220, 250 de alto. Todas las piezas entran |
| Material | **PETG**. El PLA sirve para piezas de prueba, pero se ablanda cerca del motor, del TB6600 y adentro de la carcasa cerrada |
| Boquilla | 0.4 mm |
| Cerramiento | Recomendado para `cargo_tub` y `shell_upper` (las piezas más grandes y altas), para que el PETG no se despegue |

### Filamento a comprar

| Rollo (1 kg) | Cant. | Piezas | Uso aprox. |
|---|---|---|---|
| PETG blanco | 2 | `cargo_tub`, `cargo_lid`, `cargo_roof`, `lidar_mount`, `shell_upper` | ~1.09 kg |
| PETG negro | 1 | `shell_lower`, `base_plate`, `housing_body`, `housing_cover`, `front_beam`, `knuckle_L/R`, `tie_rod`, `drag_link`, `servo_mount`, `camera_pod` ×2 | ~0.63 kg |
| PETG de cualquier color | 1 | Engranajes, columnas, `deck_mid`, `deck_top`, `cargo_floor` | ~0.56 kg |
| PETG natural o transparente | restos | `light_diffuser` | 6 g |
| PETG naranja | restos | `flag_pennant` (o un banderín de tela) | 10 g |

Las masas son de las piezas macizas (el máximo): suman ~2.3 kg. Con el relleno recomendado se usa menos, pero las carcasas son casi todo pared y pesan casi lo mismo que macizas.

---

## 3. Medir antes de imprimir

Medí con calibre los componentes que compraste. Si algo no coincide, se cambia el parámetro en el CAD y se regeneran las piezas (sección 8) **antes** de gastar plástico.

| Qué medir | Valor del diseño | Afecta a | Parámetro |
|---|---|---|---|
| Celda de carga | 80 × 12.7 × 12.7; 2 agujeros por extremo, a 5 y 20 mm de cada punta (colisos de ±2 mm) | `cargo_tub`, `cargo_floor` | `LOAD_CELL` en `cad/chassis.py` |
| Orejas del LiDAR LD20 | Una adelante a 35.3 del centro; dos atrás a 36.0 y ±18 de lado; Ø3.2 | `lidar_mount` | `LD20["holes"]` en `cad/electronics.py` |
| Brazo del servo | Agujero a 20 mm del centro | `drag_link` | `HORN_R` en `cad/chassis.py` |
| Eje del NEMA17 | Ø5 con cara plana a 4.5 del lado opuesto | `motor_pinion_17T` | — |
| Jetson Nano | Agujeros a 86 × 58 | `deck_top` | — |
| Batería | Entra en 140 × 45 × 40 | `deck_mid` | — |
| Imanes | Ø8 × 3 (alojamiento Ø8.3 × 3.2) | `cargo_tub`, `cargo_lid` | — |
| Insertos M3 × 5.7 | Agujero de Ø4.0 × 6 | `deck_mid`, `deck_top` | `INSERT_D` en `cad/body_dims.py` |
| Tira LED WS2812B | 10 × 3 mm | `shell_lower`, `light_diffuser` | `STRIP_W`, `STRIP_T` en `cad/body_dims.py` |
| Varilla del mástil | Ø4 (alojamiento Ø4.2 × 25) | `shell_upper` | `MAST_D` en `cad/body_dims.py` |
| **Cámaras IMX219-160** | **Provisorio** (Waveshare no publica estas medidas): agujeros 21 × 12.5, Ø2.2; fila de arriba a 2 mm del borde; lente centrada, Ø8 y 9 mm de alto | Solo `camera_pod` | `CAM_HOLES`, `CAM_HOLE_ROW_Z`, `CAM_LENS_DZ`, `CAM_LENS_D`, `CAM_LENS_H` en `cad/body_dims.py` |

La ventana de las cámaras en `shell_upper` (26 × 26) absorbe las diferencias: **se puede imprimir la carcasa antes de medir las cámaras**. Solo los dos `camera_pod` esperan a la medición.

---

## 4. Parámetros del slicer

| Pieza | Capa | Perímetros | Relleno | Notas |
|---|---|---|---|---|
| Engranajes (`motor_pinion_17T`, `compound_gear_40T_19T`, `axle_gear_31T`) | **0.15 mm** | 4 | 60 % o más | El diente de módulo 1.25 es fino |
| `shell_lower`, `shell_upper` | 0.2 mm | **6** | — | La pared es de 2.5 mm: con 6 perímetros queda maciza. Activar los ajustes de puentes (ventanas de 28 mm, ranuras de 4 mm) |
| `cargo_floor`, `cargo_lid`, `cargo_roof` | 0.2 mm | 4 | 30 % | |
| `light_diffuser` | 0.2 mm | 2 | 100 % | Para que difunda parejo |
| `camera_pod` | 0.2 mm | — | 100 % | Pieza chica |
| Resto | 0.2 mm | 3 | 30 % | |

Temperaturas: las de la etiqueta de tu PETG (típico: boquilla 230–250 °C, cama 70–85 °C).

Soportes: **solo donde lo dice la tabla de placas.** Las piezas se diseñaron para imprimirse sin soporte en la orientación indicada.

---

## 5. Placas, en orden

Empezá por la placa 1: son piezas chicas y sirven para comprobar el ajuste antes de imprimir las grandes.

| # | Placa | Piezas | Color | Orientación sobre la cama | Masa maciza |
|---|---|---|---|---|---|
| 1 | Prueba de ajuste | `motor_pinion_17T`, `axle_gear_31T` | Cualquiera | Piñón con los dientes sobre la cama y el cubo hacia arriba; engranaje del eje plano | 20 g |
| 2 | Engranaje doble | `compound_gear_40T_19T` | Cualquiera | Engranaje grande sobre la cama | 27 g |
| 3 | Caja de engranajes | `housing_body`, `housing_cover` | Negro | Cuerpo con la pared gruesa sobre la cama y la cavidad hacia arriba; tapa con la cara interior sobre la cama | 162 g |
| 4 | Placa base | `base_plate` | Negro | Cara superior hacia arriba (alojamientos de tuerca abajo) | 166 g |
| 5 | Dirección | `knuckle_L`, `knuckle_R`, `tie_rod`, `drag_link` | Negro | Manguetas con la cara exterior (lado rueda) sobre la cama; barras planas | 44 g |
| 6 | Soportes | `front_beam`, `servo_mount`, `lidar_mount` | Negro (`lidar_mount` en **blanco**) | Viga con la base plana sobre la cama **y soportes bajo los dos extremos**; soporte del servo con la base sobre la cama; `lidar_mount` con la placa sobre la cama, pared y postes hacia arriba | 103 g |
| 7 | Columnas | 4 × `column_lower_x4`, 4 × `column_upper_x4`, 4 × `column_cargo_x4` | Cualquiera | De pie, con brim de 5 mm (son finas y altas) | 88 g |
| 8 | Nivel medio | `deck_mid` | Cualquiera | **Cara superior sobre la cama**: los bloques de los insertos quedan hacia arriba y sus agujeros horizontales | 126 g |
| 9 | Nivel superior | `deck_top` | Cualquiera | Igual que `deck_mid` | 129 g |
| 10 | Tapa y techo | `cargo_lid`, `cargo_roof` | Blanco | **Cara de arriba sobre la cama** (labios, bisagras y alojamientos de imán hacia arriba) | 130 g |
| 11 | Piso balanza | `cargo_floor` | Cualquiera | **Cara de arriba sobre la cama** (nervios hacia arriba) | 170 g |
| 12 | Cubeta | `cargo_tub` | Blanco | Fondo sobre la cama, abierta hacia arriba. Brim de 5 mm. Sin soportes: las bisagras tienen un refuerzo a 60°. Es la impresión más larga (más de un día) | 533 g |
| 13 | Carcasa inferior | `shell_lower` | Negro | **Boca abajo**: el borde superior sobre la cama, así la nariz y la muesca del eje salen sin soporte. Soporte "solo sobre la cama" si el slicer lo pide bajo los pads de los tornillos (~5 cm³). En una cama de 220 × 220, **en diagonal**: de frente entra con 1.5 mm de margen | 177 g |
| 14 | Carcasa superior | `shell_upper` | Blanco | Derecha: el borde inferior sobre la cama. Brim de 5 mm, sin soportes. Es la pieza más alta (195 mm) | 391 g |
| 15 | Difusor | `light_diffuser` | Natural / transparente | El ala (cara plana grande) sobre la cama, lengüetas hacia arriba | 6 g |
| 16 | Banderín | `flag_pennant` | Naranja | Plano, con el manguito acostado sobre la cama | 10 g |
| 17 | Cámaras | 2 × `camera_pod` | Negro | La cara exterior (la lengüeta que queda al ras) sobre la cama, postes hacia arriba. **Después de medir las cámaras** (sección 3) | 8 g |

Checklist:

- [ ] Placa 1 impresa y probada (sección 6) antes de seguir.
- [ ] Placas 2 a 16 impresas.
- [ ] Cámaras medidas, `camera_pod` corregido si hizo falta y placa 17 impresa.

---

## 6. Post-proceso

Mechas para repasar **a mano** (girando la mecha con los dedos o con un mango, sin taladro): 3.2, 3.4, 4.2, 5.2, 5.5 y 8.0 mm.

- [ ] Sacar soportes y brim. Lijar las rebabas de las caras que apoyan contra otra pieza.
- [ ] **Prueba de ajuste (placa 1):**
  - El piñón entra en el eje del NEMA17 con la cara plana alineada.
  - El engranaje de 31 entra en la varilla de Ø8.
  - Si entran muy justos, repasar con mecha de 5.2 u 8.0 a mano. Si quedan flojos, el prisionero los fija igual.
- [ ] Repasar los agujeros pasantes:

  | Mecha | Dónde |
  |---|---|
  | 3.2 | Tornillos M3, pivotes de las barras de dirección, nudillos de las bisagras (tapa + cubeta alineadas) |
  | 3.4 | Los 8 agujeros de las carcasas |
  | 4.2 | Pivotes M4 de las manguetas y alojamiento del mástil (atrás a la izquierda de `shell_upper`) |
  | 5.2 | Tornillo M5 del engranaje doble |
  | 5.5 | Agujeros de la celda de carga (cubeta y piso) |
  | 8.0 | Ejes delanteros M8 en las manguetas |

- [ ] **No repasar** los agujeros piloto de 2.6 (autorroscantes M3) ni los de 1.7 de los `camera_pod` (autorroscantes M2): la rosca la forma el tornillo.
- [ ] **Insertos roscados:** con el soldador a ~230 °C (con punta para insertos si tenés), presionar un inserto M3 × 5.7 en cada uno de los 4 bloques de `deck_mid` y de `deck_top`, hasta que quede al ras de la cara del bloque. Mantenerlo derecho: el tornillo entra horizontal desde la carcasa.
- [ ] **Tuercas cautivas:**
  - M3 en los alojamientos hexagonales de la cara inferior de `base_plate` y en la caja de engranajes. Si una no entra, calentarla con el soldador y presionarla.
  - 4 tuercas M4 en las ranuras laterales de `servo_mount`.
- [ ] **Asientos de rodamiento:** tienen 0.1 mm más que el rodamiento. Presionar con morsa sobre el aro exterior. Si queda flojo, una gota de adhesivo; si no entra, lijar el asiento parejo.
- [ ] **Difusor:** probar en seco que las tres lengüetas entran en las tres ventanas de la nariz de `shell_lower` y quedan al ras por fuera. Si entran justo, lijar las lengüetas, no las ventanas.
- [ ] **Engrane:** el piñón y el engranaje doble deben girar juntos sin trabarse, apoyados sobre la mesa a 35.7 mm entre centros.

---

## 7. Problemas típicos

| Problema | Qué hacer |
|---|---|
| `shell_upper` o `cargo_tub` se despegan de las esquinas | Cerramiento, brim de 5 mm (o más), cama limpia con alcohol isopropílico, sin ventilador de capa en las primeras capas |
| Puentes caídos en las ventanas de luz (28 mm) o en las rejillas | Activar los ajustes de puentes del slicer, bajar la velocidad de puente, ventilador al máximo en puentes |
| Engranajes con dientes deformados | Capa de 0.15, menos velocidad en perímetros externos, revisar que no haya *elephant foot* en la primera capa (compensación de pie de elefante del slicer) |
| El borde del chaflán trasero de `shell_upper` sale redondeado | Esperable: es un filo que la boquilla no puede reproducir. No afecta el armado |
| Un agujero no deja pasar el tornillo | Repasar con la mecha de la sección 6, a mano |

---

## 8. Si cambia algo del diseño

El CAD es paramétrico: las piezas se regeneran a partir de los scripts, no se editan los STL. El código CAD está en `~/CookieBot/cad` (**todavía no está en este repo**):

```bash
cd ~/CookieBot/cad
cad run body_exports.py                  # carrocería (build123d): out/body/*.step y out/*.stl
../.venv/bin/python chassis.py           # resto de las piezas + chequeo de interferencias: out/*.stl
cp out/*.stl ~/cookie-bot/stl/ && rm ~/cookie-bot/stl/REF_*.stl
```

Para actualizar también SolidWorks, ver [`../solidworks/README.md`](../solidworks/README.md).
