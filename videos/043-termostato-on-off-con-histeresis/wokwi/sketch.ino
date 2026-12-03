/*
 * Video #43 — Termostato On/Off con histéresis (Control Without Fear)
 *
 * Objetivo: encender un calefactor (relé) cuando la temperatura baja de (consigna − H)
 *           y apagarlo cuando sube de (consigna + H). Entre los dos umbrales NO se cambia
 *           el estado: esa zona se llama histéresis y evita que el relé "parpadee".
 *
 * Placa: Arduino Uno en Wokwi (https://wokwi.com). No hace falta hardware físico.
 * Requisitos: ninguna librería externa. Pega sketch.ino y diagram.json en un proyecto nuevo de Wokwi.
 *
 * Conexiones (las trae diagram.json):
 *   A0  potenciómetro "Consigna"        -> 15 a 30 °C
 *   A1  potenciómetro "Temp. exterior"  -> 0 a 20 °C (perturbación, solo en modo simulado)
 *   A2  sensor NTC                      -> temperatura medida (solo si MODO_SIMULADO = 0)
 *   D7  módulo de relé (IN)             -> calefactor
 *   D8  LED rojo con resistencia 220 Ω  -> calefactor encendido
 *   D13 LED integrado "L"               -> igual que el calefactor
 *
 * Modos:
 *   MODO_SIMULADO = 1: el código simula un cuarto de primer orden (video #21) con el calefactor
 *                      incluido; la temperatura responde al relé, a la consigna y al exterior.
 *                      El tiempo está acelerado: 1 s real = ACEL s simulados.
 *   MODO_SIMULADO = 0: lee el sensor NTC; tú mueves su temperatura a mano para "enfriar" o
 *                      "calentar" el cuarto y ves cómo reacciona el relé (el relé no cambia la temperatura).
 *
 * Errores posibles:
 *   - El LED no enciende: revisa que la resistencia esté entre D8 y el ánodo (pata A) del LED.
 *   - La temperatura no sube hasta la consigna: con exterior muy frío el calefactor (K_CAL) no alcanza;
 *     sube la temperatura exterior o baja la consigna. Es el efecto de un calefactor subdimensionado.
 *
 * Serial (115200): líneas "T:...,Encender:...,Apagar:...,Calefactor:..." para el Serial Plotter
 * (si tu versión de Wokwi no lo muestra, usa el Monitor Serie).
 */

#define MODO_SIMULADO 1

// --- Pines ---
const uint8_t PIN_CONSIGNA = A0;
const uint8_t PIN_EXTERIOR = A1;
const uint8_t PIN_NTC      = A2;
const uint8_t PIN_RELE     = 7;
const uint8_t PIN_LED      = 8;

// --- Parámetros del control ---
const float HIST = 1.0;               // media banda de histéresis [°C]; banda total = 2 * HIST

// --- Parámetros del cuarto simulado (primer orden: tau, K) ---
const float TAU_S      = 1200.0;      // constante de tiempo del cuarto [s simulados] (20 min)
const float K_CAL      = 20.0;        // °C que sube el equilibrio con el calefactor encendido
const float ACEL       = 60.0;        // 1 s real = 60 s simulados
const float T_INICIAL  = 18.0;        // temperatura inicial [°C]

// --- Temporización ---
const unsigned long PERIODO_MS   = 100;   // paso de control y de simulación
const unsigned long IMPRIME_CADA = 500;   // impresión por Serial

float temperatura = T_INICIAL;
bool calefactor = false;
unsigned long tPrevio = 0;
unsigned long tImprime = 0;

float leerConsigna() {
  return 15.0 + 15.0 * analogRead(PIN_CONSIGNA) / 1023.0;
}

float leerExterior() {
  return 20.0 * analogRead(PIN_EXTERIOR) / 1023.0;
}

float leerNTC() {
  const float BETA = 3950;                              // debe coincidir con el atributo beta del NTC
  int v = constrain(analogRead(PIN_NTC), 1, 1022);      // evita dividir entre cero
  return 1 / (log(1 / (1023. / v - 1)) / BETA + 1.0 / 298.15) - 273.15;
}

// Integra el cuarto un paso (Euler): dT/dt = (T_ext + K*u - T) / tau
void simularCuarto(float dtSim, float tExt, bool encendido) {
  float tEq = tExt + (encendido ? K_CAL : 0.0);
  temperatura += dtSim * (tEq - temperatura) / TAU_S;
}

// Control On/Off con histéresis: solo cambia el estado al cruzar un umbral
bool controlHisteresis(float t, float consigna, bool estadoActual) {
  if (t < consigna - HIST) return true;      // demasiado frío: encender
  if (t > consigna + HIST) return false;     // demasiado caliente: apagar
  return estadoActual;                       // dentro de la banda: mantener
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_RELE, OUTPUT);
  pinMode(PIN_LED, OUTPUT);
  pinMode(LED_BUILTIN, OUTPUT);
  Serial.println("# Termostato On/Off con histeresis - Control Without Fear");
}

void loop() {
  unsigned long ahora = millis();
  if (ahora - tPrevio < PERIODO_MS) return;
  tPrevio += PERIODO_MS;

  float consigna = leerConsigna();
#if MODO_SIMULADO
  float exterior = leerExterior();
  simularCuarto(ACEL * PERIODO_MS / 1000.0, exterior, calefactor);   // la planta responde al estado anterior
  float medida = temperatura;
#else
  float medida = leerNTC();
#endif

  calefactor = controlHisteresis(medida, consigna, calefactor);
  digitalWrite(PIN_RELE, calefactor ? HIGH : LOW);
  digitalWrite(PIN_LED, calefactor ? HIGH : LOW);
  digitalWrite(LED_BUILTIN, calefactor ? HIGH : LOW);

  if (ahora - tImprime >= IMPRIME_CADA) {
    tImprime = ahora;
    Serial.print("T:");            Serial.print(medida, 2);
    Serial.print(",Encender:");    Serial.print(consigna - HIST, 2);
    Serial.print(",Apagar:");      Serial.print(consigna + HIST, 2);
    Serial.print(",Calefactor:");  Serial.println(calefactor ? consigna + HIST + 1.0 : consigna - HIST - 1.0, 2);
  }
}
