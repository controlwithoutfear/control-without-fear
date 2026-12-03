// Prueba en PC del sketch (no es parte de Wokwi): compila sketch.ino con un "Arduino falso" y registra la salida.
// Compilar: python -m ziglang c++ -std=c++17 wokwi/test_harness.cpp -o test_harness   (o g++)
#include <cstdio>
#include <cmath>
#include <cstdint>
#include <string>
#define A0 0
#define A1 1
#define A2 2
#define OUTPUT 1
#define HIGH 1
#define LOW 0
#define LED_BUILTIN 13
typedef uint8_t byte_t;
static unsigned long g_millis = 0;
static int g_analog[3] = {477, 512, 512};
static int g_pins[32];
static long g_switches = 0;
static int constrain(int v, int lo, int hi){ return v<lo?lo:(v>hi?hi:v); }
unsigned long millis(){ return g_millis; }
int analogRead(int p){ return g_analog[p]; }
void pinMode(int, int){}
void digitalWrite(int p, int v){ if (p==7 && g_pins[7]!=v) g_switches++; g_pins[p]=v; }
struct SerialT {
  FILE* f=nullptr;
  void begin(long){}
  void print(const char* s){ fputs(s,f); }
  void println(const char* s){ fputs(s,f); fputc('\n',f); }
  void print(double v,int d){ fprintf(f,"%.*f",d,v); }
  void println(double v,int d){ fprintf(f,"%.*f\n",d,v); }
} Serial;
#include "sketch.ino"
int main(){
  Serial.f = fopen("wokwi/serial_log.txt","w");
  setup();
  FILE* csv = fopen("wokwi/trace.csv","w"); fprintf(csv,"t_sim_s,T,heater,switches\n");
  // 3 horas simuladas = 180 s reales; a los 90 s reales el exterior baja de 10 a 5 C (pot2: 512 -> 256)
  for (unsigned long ms=0; ms<=180000; ms+=10){
    if (ms==90000) g_analog[1]=256;
    g_millis = ms; loop();
    if (ms%1000==0) fprintf(csv,"%.0f,%.3f,%d,%ld\n", ms/1000.0*ACEL, temperatura, g_pins[7], g_switches);
  }
  fclose(csv); fclose(Serial.f);
  printf("conmutaciones totales: %ld\n", g_switches);
  return 0;
}
