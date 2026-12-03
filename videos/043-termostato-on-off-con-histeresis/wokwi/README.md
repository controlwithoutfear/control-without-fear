# Proyecto de Wokwi — Termostato On/Off con histéresis (video #43)

Archivos: `sketch.ino` (código de Arduino Uno) y `diagram.json` (circuito). No necesitas hardware.

## Cómo abrirlo
1. Entra a https://wokwi.com y crea un proyecto nuevo con **Arduino Uno**.
2. Abre la pestaña `sketch.ino` y reemplaza todo su contenido con el de este `sketch.ino`.
3. Abre la pestaña `diagram.json` y reemplaza todo su contenido con el de este `diagram.json`. Si el editor de diagrama no se actualiza, vuelve a abrir la pestaña.
4. Presiona el botón verde **Start the simulation**.

## Cómo está armado el circuito
El Arduino Uno queda arriba. Debajo, en una fila: potenciómetro 1 (consigna), potenciómetro 2 (temperatura exterior) y el sensor NTC. En la fila de abajo: el módulo de relé, la resistencia de 220 Ω y el LED rojo. Los potenciómetros están girados 180° para que sus pines apunten hacia la placa. Ningún cable cruza por encima del Uno: la alimentación baja por el hueco entre la placa y los sensores; D7, D8 y el GND del LED rodean la placa por los costados.

## Tabla de conexiones
Úsala si prefieres cablear a mano en el editor (o para seguir el video). Rojo = 5 V, negro = GND; cada señal tiene su propio color.

| Componente | Pin del componente | Pin del Arduino | Color | Para qué sirve |
|---|---|---|---|---|
| Potenciómetro 1 (consigna) | VCC | 5V | rojo | Alimentación |
| Potenciómetro 1 (consigna) | GND | GND | negro | Alimentación |
| Potenciómetro 1 (consigna) | SIG | A0 | verde | Consigna de 15 a 30 °C |
| Potenciómetro 2 (temp. exterior) | VCC | 5V | rojo | Alimentación |
| Potenciómetro 2 (temp. exterior) | GND | GND | negro | Alimentación |
| Potenciómetro 2 (temp. exterior) | SIG | A1 | dorado | Temperatura exterior de 0 a 20 °C |
| Sensor NTC | VCC | 5V | rojo | Alimentación |
| Sensor NTC | GND | GND | negro | Alimentación |
| Sensor NTC | OUT | A2 | naranja | Medida real (solo si `MODO_SIMULADO` es 0) |
| Módulo de relé | VCC | 5V | rojo | Alimentación |
| Módulo de relé | GND | GND | negro | Alimentación |
| Módulo de relé | IN | D7 | azul | Calefactor |
| Resistencia 220 Ω + LED rojo | un extremo de la resistencia | D8 | morado | Calefactor encendido |
| Resistencia 220 Ω + LED rojo | el otro extremo → ánodo (A) del LED | — | morado | En serie con el LED |
| LED rojo | cátodo (C) | GND | negro | Retorno a tierra |

En el Arduino Uno, `GND` aparece en varios pines equivalentes. El `diagram.json` usa `GND.2` para los potenciómetros y el NTC, `GND.3` para el relé y `GND.1` (el de la fila digital, junto al pin 13) para el cátodo del LED.

## Qué verás
- La temperatura simulada sube y baja entre 21 y 23 °C (consigna 22 °C, H = 1 °C).
- El LED rojo y el módulo de relé siguen al calefactor (D8 y D7).
- El Monitor Serie (y el Serial Plotter, si tu versión lo muestra) imprime `T`, `Encender`, `Apagar` y `Calefactor`.

## Controles
| Pieza | Qué hace |
|---|---|
| Potenciómetro 1 (A0) | Consigna de 15 a 30 °C (inicia en 22 °C) |
| Potenciómetro 2 (A1) | Temperatura exterior de 0 a 20 °C (inicia en 10 °C); muévelo para crear una perturbación |
| NTC (A2) | Solo se usa si cambias `#define MODO_SIMULADO 0`; mueve su temperatura a mano |

## Parámetros que puedes cambiar en `sketch.ino`
- `HIST`: media banda de histéresis (prueba 0.25, 0.5, 1 y 2).
- `K_CAL`: potencia del calefactor en °C; con exterior muy frío y `K_CAL` bajo, el calefactor no alcanza la consigna.
- `ACEL`: aceleración del tiempo (60 = 1 s real equivale a 60 s simulados).

## Notas de verificación
- El sketch se compiló y se corrió en Wokwi: la temperatura se mantiene alrededor de 21–23 °C y el relé/LED siguen al calefactor. También se verificó en una PC con un "Arduino falso" (`test_harness.cpp`); su comportamiento coincide con las fórmulas del video.
- Esta versión del `diagram.json` solo reacomoda las piezas y enruta los cables por fuera de la placa, para que sea más fácil copiar el proyecto. Las conexiones y el sketch no cambiaron.
- El contacto del relé no se usa para encender el LED, porque la documentación de Wokwi describe la polaridad del módulo de forma ambigua; el LED se maneja directamente desde D8.
- Para ESP32: cambia `A0`, `A1`, `A2` por pines ADC válidos, ajusta el rango del convertidor (4095 en lugar de 1023) y la tensión de referencia.
