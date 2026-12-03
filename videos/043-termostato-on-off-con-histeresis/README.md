# Video #043 — Termostato On/Off con Histéresis (Arduino + Wokwi)

**Título (ES):** Termostato con Histéresis en Arduino: Proyecto Paso a Paso en Wokwi  
**Title (EN):** Thermostat with Hysteresis on Arduino: Step-by-Step Wokwi Project  
**Canal:** [Control Without Fear (@Controlwithoutfear)](https://www.youtube.com/@Controlwithoutfear)  
**Serie:** Control básico · **Nivel:** Básico · **Prerrequisitos:** #021 (respuesta de primer orden), #041 y #042 (On/Off e histéresis)  
**Siguiente:** #044 (short) y #045

El enlace directo al video se añadirá cuando esté publicado.

---

## Qué hay en esta carpeta

| Carpeta | Contenido |
|---------|-----------|
| [`wokwi/`](wokwi/) | **Proyecto para Arduino Uno:** `sketch.ino`, `diagram.json`, un README para abrirlo en Wokwi y el arnés de pruebas en C++. |
| [`matlab/`](matlab/) | `termostato_histeresis.m`: simula el cuarto con termostato, compara con las fórmulas del periodo y barre H y el ruido (sin toolboxes). |
| [`simulink/`](simulink/) | Instrucciones para armar el modelo con un bloque **Relay**. No se incluye un `.slx` precompilado. |
| [`python/`](python/) | Simulación con `python-control` y comprobación de la traza del sketch, más `resultados.txt` y gráficas. |
| [`manim/`](manim/) | Escena `Histeresis`: la temperatura oscila entre 21 y 23 °C y el calefactor conmuta. |
| [`diagrams/`](diagrams/) | Curva de histéresis, lazo del termostato y conexiones de Wokwi (PNG y SVG). |

---

## Cómo ejecutarlo

### Wokwi (sin hardware)
Sigue [`wokwi/README.md`](wokwi/README.md): crea un proyecto Arduino Uno en [wokwi.com](https://wokwi.com/), pega `sketch.ino` y `diagram.json`, y pulsa **Start**. Potenciómetro 1 = consigna, potenciómetro 2 = temperatura exterior.

### MATLAB
Abre `matlab/termostato_histeresis.m` y pulsa **Run**. Resultado esperado: periodo ≈ 503 s y calefactor encendido ≈ 59 % con exterior de 10 °C; ≈ 977 s y 85 % con 5 °C.

### Simulink
Sigue [`simulink/simulink_instrucciones.md`](simulink/simulink_instrucciones.md).

### Python
```bash
pip install numpy matplotlib control
python python/sim_histeresis.py
```
Muestra los periodos de la simulación y de la traza del sketch (`wokwi/trace.csv`) y vuelve a generar las gráficas.

### Probar la lógica del sketch en tu PC (opcional)
`wokwi/test_harness.cpp` incluye `sketch.ino` con un "Arduino falso" y escribe `wokwi/trace.csv`. Desde la carpeta de este video:
```bash
(cd wokwi && g++ -std=c++17 test_harness.cpp -o /tmp/th) && /tmp/th
```
El programa escribe `wokwi/trace.csv` y `wokwi/serial_log.txt` relativos a la carpeta desde donde lo ejecutas.

### Manim (opcional)
```bash
cd manim
manim -pqh escena_histeresis.py Histeresis
```
La escena no se ha renderizado todavía.

---

## Modelo

Cuarto: τ·dT/dt = T_ext + K·u − T con τ = 1200 s y K = 20 °C. Termostato: enciende si T < S − H y apaga si T > S + H; si no, mantiene el estado. Consigna S = 22 °C, H = 1 °C. Periodo = τ·ln((T_ext+K−21)/(T_ext+K−23)) + τ·ln((23−T_ext)/(21−T_ext)) ≈ 502 s con T_ext = 10 °C.

> **Nota.** El sketch usa un cuarto *simulado* dentro del Arduino (con `MODO_SIMULADO 1`); no controla un calefactor real. El proyecto es educativo.

---

## License / Licencia
The code in this folder is MIT-licensed (see the repository root). The video and its scripts are not; all rights reserved.

El código de esta carpeta está bajo la licencia MIT del repositorio. El video y sus guiones no; todos los derechos reservados.

## English summary
An On/Off thermostat with hysteresis (turn on below S−H, off above S+H) running on an Arduino Uno in the free Wokwi simulator, with a simulated first-order room. Includes the Wokwi project, MATLAB script, Simulink (Relay block) instructions, a python-control simulation and a Manim scene (not yet rendered). Run `python python/sim_histeresis.py`.
