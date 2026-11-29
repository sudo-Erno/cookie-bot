# cookie-bot

Robot de delivery autónomo, con carrocería inspirada en los robots de reparto de Starship Technologies. Lleva hasta 5 kg en una caja con balanza y navega con una Jetson Nano, un LiDAR LD20 y un par de cámaras estéreo.

| Frente | Atrás |
|---|---|
| ![CookieBot v2, frente](docs/img/cookiebot_v2_frente.png) | ![CookieBot v2, atrás](docs/img/cookiebot_v2_atras.png) |

- **Tracción:** trasera, con un NEMA17 y una caja de engranajes impresa (3.84 : 1), ~0.40 m/s.
- **Dirección:** delantera tipo Ackermann con servo MG996R.
- **Control:** Arduino Uno para motor, servo, balanza y luces; Jetson Nano para la navegación (ROS 2).
- **Sensores:** LiDAR LD20, 2 cámaras IMX219-160 (160°), celda de carga de 5 kg.
- **Carrocería:** carcasa inferior negra con barra de luz, carcasa superior blanca, mástil con banderín.
- **Medidas:** ~257 × 205 × 367 mm (571 hasta la punta del mástil), ~3.7 kg vacío.

**Estado:** diseño verificado por software (sin interferencias, imprimible en FDM). Todavía no se imprimió ni se armó. Las ruedas están pendientes de diseño.

## Cómo construirlo

Seguir los documentos en este orden:

1. [**Componentes a comprar**](docs/COMPONENTES.md): electrónica, ferretería, conectores y herramientas.
2. [**Impresión 3D**](docs/IMPRESION_3D.md): qué medir antes, parámetros del slicer, 17 placas en orden y post-proceso.
3. [**Armado completo**](docs/ARMADO.md): mecánica, electrónica, cableado, carrocería, caja de carga y puesta en marcha.

## Esquemas

### Mecánica interna

| Caja de engranajes | Engranajes, vista lateral |
|---|---|
| ![Caja de engranajes](docs/img/esquema_caja_engranajes.png) | ![Engranajes](docs/img/esquema_engranajes_lateral.png) |

| Placa base y dirección | Placa base en planta |
|---|---|
| ![Placa base y dirección](docs/img/esquema_base_iso.png) | ![Placa base en planta](docs/img/esquema_base_planta.png) |

| Niveles (sin caja ni carrocería) | Caja de carga con la tapa abierta |
|---|---|
| ![Niveles](docs/img/esquema_niveles.png) | ![Caja de carga](docs/img/esquema_caja_carga.png) |

Vistas de desarrollo, sin la carrocería v2 ni sus colores finales. La geometría vigente es la de [`stl/`](stl/) y [`solidworks/step/`](solidworks/step/).

### Organización por niveles

```
 z 367 ─┐   LD20 en su pedestal
 z 315 ─┤   techo fijo │ tapa con bisagra trasera          ┐
        │        CAJA DE CARGA + balanza                  │ carcasa superior
 z 172 ─┤   cámaras estéreo (al frente)                    │ (blanca)
 z 143 ─┤   NIVEL SUPERIOR: Jetson Nano                    ┘
 z 120 ─┤   ── unión de carcasas ──                        ┐
 z 94  ─┤   NIVEL MEDIO: batería, Arduino, conversores     │ carcasa inferior
 z 17  ─┤   PLACA BASE: caja de engranajes, TB6600, servo  │ (negra)
 z 0   ─┘   piso                                           ┘
```

### Conexiones

```
 LD20 ──── adaptador USB ──┐
 cámara izq ── CSI ──► CAM0│
 cámara der ── CSI ──► CAM1│
                    ┌──────┴──────┐  USB  ┌───────────────┐
 conversor 5 V ───► │ Jetson Nano │ ────► │  Arduino Uno  │
                    └─────────────┘       └───────┬───────┘
                                                  ├─ D2/D3/D4 ─► TB6600 ─► NEMA17
                                                  ├─ D9 ───────► servo MG996R
                                                  ├─ D5/D6 ────► HX711 ─ celda 5 kg
                                                  └─ D7 ───────► tira LED WS2812B

 batería 4S ─ fusible 10 A ─ interruptor ─┬─► TB6600
                                          ├─► conversor 5 V ─► Jetson, tira LED
                                          └─► conversor 6 V ─► servo
```

Detalle completo, con cables y pines, en la sección 6 de [`docs/ARMADO.md`](docs/ARMADO.md).

## Qué hay en este repo

| Carpeta | Contenido |
|---|---|
| [`docs/`](docs/) | Guías de compra, impresión y armado; imágenes |
| [`stl/`](stl/) | Piezas para imprimir, una por archivo |
| [`solidworks/`](solidworks/) | STEP de todas las piezas, macro que arma el ensamblaje en SolidWorks y las piezas y ensamblajes nativos ([README](solidworks/README.md)) |
| [`firmware/`](firmware/) | Programas de prueba del Arduino: motor y servo, balanza |
| [`ros2/`](ros2/) | Paquetes de ROS 2 de la Jetson: LiDAR, cámaras, percepción y navegación |

El CAD paramétrico que genera los STL y STEP (CadQuery y build123d) está en `~/CookieBot/cad`, todavía fuera de este repo.
