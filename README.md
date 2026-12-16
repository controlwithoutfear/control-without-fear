# Control Without Fear

Código de ejemplo del canal de YouTube **[Control Without Fear](https://www.youtube.com/@Controlwithoutfear)** (`@Controlwithoutfear`): teoría de control, PID, MATLAB, Simulink, LabVIEW y Arduino.

Este repositorio acompaña los videos del canal. Aquí encuentras los scripts, modelos, diagramas y simulaciones de cada episodio, para que puedas reproducir lo que se muestra en pantalla.

> **Licencia.** El código de este repositorio se publica bajo la licencia [MIT](LICENSE). Los videos, guiones, miniaturas y el resto del contenido audiovisual del canal **no** están cubiertos por esa licencia: todos los derechos reservados.

---

## Cómo está organizado

```
control-without-fear/
├── README.md
├── LICENSE                  # MIT (solo el código de este repo)
├── requirements.txt         # dependencias opcionales de Python
└── videos/
    ├── 001-que-es-un-sistema-de-control/
    ├── 002-algebra-esencial-para-control/
    ├── 021-respuesta-temporal-de-primer-orden/
    └── 043-termostato-on-off-con-histeresis/
        ├── README.md
        ├── matlab/          # scripts .m
        ├── simulink/        # instrucciones para armar el modelo .slx
        ├── python/          # simulación equivalente y gráficas
        ├── manim/           # escenas de animación
        ├── diagrams/        # diagramas SVG y PNG
        └── wokwi/           # (solo videos con Arduino) sketch.ino + diagram.json
```

Cada video tiene su propia carpeta `videos/NNN-slug/`. Conforme se publiquen más episodios, se irán añadiendo carpetas y filas a la tabla de abajo.

En videos posteriores también aparecerán carpetas para Arduino (simulable en [Wokwi](https://wokwi.com/)), LabVIEW u otras herramientas, cuando el episodio las use.

---

## Índice de videos

| # | Título | Carpeta | Herramientas |
|---|--------|---------|--------------|
| 001 | [¿Qué es un Sistema de Control? Lazo Abierto vs Lazo Cerrado](videos/001-que-es-un-sistema-de-control/) | [`videos/001-que-es-un-sistema-de-control`](videos/001-que-es-un-sistema-de-control/) | MATLAB, Simulink, Python |
| 002 | [Álgebra para Control: Despejar, Polinomios y Raíces (Paso a Paso)](videos/002-algebra-esencial-para-control/) | [`videos/002-algebra-esencial-para-control`](videos/002-algebra-esencial-para-control/) | MATLAB, Python, Manim |
| 003 | [Números Complejos para Control: Plano Complejo y Forma Polar (Paso a Paso)](videos/003-numeros-complejos-para-control/) | [`videos/003-numeros-complejos-para-control`](videos/003-numeros-complejos-para-control/) | MATLAB, Python, Manim |
| 004 | [Ecuaciones Diferenciales Explicadas Fácil: Qué Son y Cómo Modelan Sistemas](videos/004-ecuaciones-diferenciales-explicadas-facil/) | [`videos/004-ecuaciones-diferenciales-explicadas-facil`](videos/004-ecuaciones-diferenciales-explicadas-facil/) | MATLAB, Python, Manim |
| 021 | [Respuesta de Primer Orden y Constante de Tiempo (τ): el 63.2 % Explicado](videos/021-respuesta-temporal-de-primer-orden/) | [`videos/021-respuesta-temporal-de-primer-orden`](videos/021-respuesta-temporal-de-primer-orden/) | MATLAB, Simulink, Python, Manim |
| 043 | [Termostato con Histéresis en Arduino: Proyecto Paso a Paso en Wokwi](videos/043-termostato-on-off-con-histeresis/) | [`videos/043-termostato-on-off-con-histeresis`](videos/043-termostato-on-off-con-histeresis/) | Arduino (Wokwi), MATLAB, Simulink, Python |

El enlace de YouTube de cada episodio se añadirá aquí cuando el video esté publicado.

---

## Cómo ejecutar

### MATLAB

1. Abre MATLAB (se recomienda [Control System Toolbox](https://www.mathworks.com/products/control.html) para `tf`, `feedback` y `lsim`).
2. Entra a la carpeta `matlab/` del video.
3. Abre el archivo `.m` y pulsa **Run**.

Si no tienes esa toolbox, sigue las instrucciones de Simulink del mismo video, o usa la simulación en Python. En algunos casos también funciona [GNU Octave](https://octave.org/) con el paquete `control`.

### Python

En la carpeta del video (o desde la raíz del repo, ajustando la ruta):

```bash
python -m venv .venv
source .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
python videos/001-que-es-un-sistema-de-control/python/sim_lazo_abierto_vs_cerrado.py
```

Las gráficas se guardan junto al script.

### Wokwi

El video #043 incluye un proyecto de Arduino Uno listo para abrir en [Wokwi](https://wokwi.com/) (sin hardware físico): entra a `videos/043-termostato-on-off-con-histeresis/wokwi/` y sigue su `README.md` (crear un proyecto Arduino Uno, pegar `sketch.ino` y `diagram.json`, y pulsar Start). Los demás videos con Arduino o ESP32 seguirán el mismo formato.

### Animaciones (Manim, opcional)

```bash
pip install manim
# ejemplo del video #001, desde su carpeta manim/:
manim -pqh escena_lazo_cerrado.py LazoAbiertoACerrado
```

Hace falta `ffmpeg`. Si falla la instalación de pycairo o pango, consulta la [guía de instalación de Manim Community](https://docs.manim.community/en/stable/installation.html).

---

## Contribuciones

Este repositorio acompaña el canal. Si encuentras un error en un script o en un número de una simulación, abre un issue.

Canal: [youtube.com/@Controlwithoutfear](https://www.youtube.com/@Controlwithoutfear)

---

# Control Without Fear (English)

Sample code for the YouTube channel **[Control Without Fear](https://www.youtube.com/@Controlwithoutfear)** (`@Controlwithoutfear`): control theory, PID, MATLAB, Simulink, LabVIEW, and Arduino.

This repository accompanies the channel’s videos. You will find the scripts, models, diagrams, and simulations for each episode, so you can reproduce what appears on screen.

> **License.** The code in this repository is released under the [MIT](LICENSE) license. The videos, scripts, thumbnails, and other audiovisual content of the channel are **not** covered by that license: all rights reserved.

## How the repo is organized

Each episode lives under `videos/NNN-slug/` with, when relevant, `matlab/`, `simulink/`, `python/`, `manim/`, and `diagrams/`. Later videos may also include Arduino projects that you can run in [Wokwi](https://wokwi.com/) (no physical hardware required).

## Video index

| # | Title | Folder | Tools |
|---|-------|--------|-------|
| 001 | [What Is a Control System? Open Loop vs Closed Loop](videos/001-que-es-un-sistema-de-control/) | [`videos/001-que-es-un-sistema-de-control`](videos/001-que-es-un-sistema-de-control/) | MATLAB, Simulink, Python |
| 002 | [Algebra for Control Systems: Solving Equations, Polynomials and Roots (Step by Step)](videos/002-algebra-esencial-para-control/) | [`videos/002-algebra-esencial-para-control`](videos/002-algebra-esencial-para-control/) | MATLAB, Python, Manim |
| 003 | [Complex Numbers for Control Systems: Complex Plane and Polar Form (Step by Step)](videos/003-numeros-complejos-para-control/) | [`videos/003-numeros-complejos-para-control`](videos/003-numeros-complejos-para-control/) | MATLAB, Python, Manim |
| 004 | [Differential Equations Made Easy: What They Are and How They Model Systems](videos/004-ecuaciones-diferenciales-explicadas-facil/) | [`videos/004-ecuaciones-diferenciales-explicadas-facil`](videos/004-ecuaciones-diferenciales-explicadas-facil/) | MATLAB, Python, Manim |
| 021 | [First-Order Response and Time Constant (τ): The 63.2% Rule Explained](videos/021-respuesta-temporal-de-primer-orden/) | [`videos/021-respuesta-temporal-de-primer-orden`](videos/021-respuesta-temporal-de-primer-orden/) | MATLAB, Simulink, Python, Manim |
| 043 | [Thermostat with Hysteresis on Arduino: Step-by-Step Wokwi Project](videos/043-termostato-on-off-con-histeresis/) | [`videos/043-termostato-on-off-con-histeresis`](videos/043-termostato-on-off-con-histeresis/) | Arduino (Wokwi), MATLAB, Simulink, Python |

YouTube links will be added here when each episode is published.

## How to run

**MATLAB.** Open the `.m` file in the video’s `matlab/` folder and press Run. [Control System Toolbox](https://www.mathworks.com/products/control.html) is recommended (`tf`, `feedback`, `lsim`). If you do not have it, follow the Simulink instructions for that video, or use the Python simulation. [GNU Octave](https://octave.org/) with the `control` package may also work.

**Python.**

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python videos/001-que-es-un-sistema-de-control/python/sim_lazo_abierto_vs_cerrado.py
```

Plots are written next to the script.

**Wokwi.** Episode #043 includes an Arduino Uno project for [Wokwi](https://wokwi.com/) (no hardware needed): see `videos/043-termostato-on-off-con-histeresis/wokwi/README.md` (create an Arduino Uno project, paste `sketch.ino` and `diagram.json`, press Start). Future Arduino or ESP32 episodes will follow the same format.

**Manim (optional).** `pip install manim`, then from the episode’s `manim/` folder, for example: `manim -pqh escena_lazo_cerrado.py LazoAbiertoACerrado`. You need `ffmpeg`; see the [Manim Community install guide](https://docs.manim.community/en/stable/installation.html) if pycairo or pango fails.

Channel: [youtube.com/@Controlwithoutfear](https://www.youtube.com/@Controlwithoutfear)
