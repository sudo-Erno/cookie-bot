// CookieBot - prueba y calibracion de la celda de carga (5 kg) con HX711.
// Libreria: "HX711" de Bogdan Necula (Gestor de librerias del IDE de Arduino).
// Monitor serie a 115200, fin de linea "Nueva linea":
//   t          -> tara (caja vacia, tapa cerrada)
//   k <gramos> -> calibrar con un peso conocido apoyado en el centro del piso, ej: k 1000
//   (sin comando, imprime el peso cada medio segundo)
#include <HX711.h>

const int PIN_DT = 5, PIN_SCK = 6;
const long MAX_G = 5000;                        // carga maxima de diseno
float factor = 420.0;                           // cuentas por gramo: reemplazar por el valor que da la calibracion
HX711 scale;

void setup() {
  Serial.begin(115200);
  scale.begin(PIN_DT, PIN_SCK);
  scale.set_scale(factor);
  delay(500);
  scale.tare(20);
  Serial.println("t=tara  k <gramos>=calibrar");
}

void loop() {
  if (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();
    if (line == "t") {
      scale.tare(20);
      Serial.println("tara hecha");
    } else if (line.startsWith("k ")) {
      float known = line.substring(2).toFloat();
      if (known > 0) {
        scale.set_scale(1.0);
        factor = scale.get_value(20) / known;
        scale.set_scale(factor);
        Serial.print("factor = "); Serial.println(factor, 3);
        Serial.println("copiar ese valor en 'factor' y volver a cargar el programa");
      }
    }
  }
  static unsigned long last = 0;
  if (millis() - last < 500) return;
  last = millis();
  if (!scale.is_ready()) { Serial.println("HX711 no responde: revisar DT/SCK y 5 V"); return; }
  float g = scale.get_units(5);
  Serial.print(g, 0); Serial.print(" g");
  if (g > MAX_G) Serial.print("  SOBRECARGA");
  Serial.println();
}
