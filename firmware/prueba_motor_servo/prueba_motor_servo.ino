// CookieBot - prueba de servo y motor. Ruedas en el aire.
// Monitor serie a 115200: c=centro  i=izquierda  d=derecha  a=adelante  r=atras
#include <Servo.h>

const int PIN_PUL = 2, PIN_DIR = 3, PIN_ENA = 4, PIN_SERVO = 9;
const int SERVO_CENTER = 90;
const int SERVO_MIN = 58, SERVO_MAX = 125;   // ~28 grados en la rueda interior; confirmar en la puesta en marcha
Servo steer;

void pulses(long n, int hz) {
  long half_us = 500000L / hz;
  for (long i = 0; i < n; i++) {
    digitalWrite(PIN_PUL, HIGH); delayMicroseconds(half_us);
    digitalWrite(PIN_PUL, LOW);  delayMicroseconds(half_us);
  }
}

void setup() {
  pinMode(PIN_PUL, OUTPUT); pinMode(PIN_DIR, OUTPUT); pinMode(PIN_ENA, OUTPUT);
  digitalWrite(PIN_ENA, LOW);                  // habilitado en la mayoria de los TB6600
  steer.attach(PIN_SERVO);
  steer.write(SERVO_CENTER);
  Serial.begin(115200);
  Serial.println("c=centro  i=izquierda  d=derecha  a=adelante  r=atras");
}

void loop() {
  if (!Serial.available()) return;
  char c = Serial.read();
  if (c == 'c') steer.write(SERVO_CENTER);
  if (c == 'i') steer.write(SERVO_MIN);
  if (c == 'd') steer.write(SERVO_MAX);
  if (c == 'a' || c == 'r') {
    digitalWrite(PIN_DIR, c == 'a' ? HIGH : LOW);
    pulses(3200L, 200);                        // una vuelta del motor a 200 pulsos/s
  }
}
