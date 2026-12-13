# Video #004 — Ecuaciones Diferenciales Explicadas Fácil: Qué Son y Cómo Modelan Sistemas

**Título (ES):** Ecuaciones Diferenciales Explicadas Fácil: Qué Son y Cómo Modelan Sistemas  
**Title (EN):** Differential Equations Made Easy: What They Are and How They Model Systems  
**Canal:** [Control Without Fear (@Controlwithoutfear)](https://www.youtube.com/@Controlwithoutfear)  
**Serie:** Fundamentos · **Nivel:** Básico · **Prerrequisitos:** #002, #003  
**Siguiente:** #005

El enlace directo al video se añadirá cuando esté publicado.

---

## Qué hay en esta carpeta

| Carpeta | Contenido |
|---------|-----------|
| [`matlab/`](matlab/) | `ecuaciones_diferenciales.m`: la taza que se enfría (solución exacta, Euler con cuatro pasos y `ode45`), el cuarto con calefactor, la masa-resorte-amortiguador y el tanque no lineal. No necesita toolboxes. Incluye `resultados_octave.txt` (salida de referencia en GNU Octave). |
| [`python/`](python/) | `sim_ecuaciones_diferenciales.py`: la misma simulación en Python, verificada con `assert`; gráficas de referencia y `resultados.txt`. |
| [`manim/`](manim/) | Escena `DerivadaTaza`: la derivada como pendiente de la curva de la taza. |
| [`diagrams/`](diagrams/) | La derivada como pendiente, de la EDO al álgebra con e^(st), y vocabulario (orden, lineal, homogénea) (PNG y SVG). Se regeneran con `python diagrams/make_diagrams.py`. |

---

## Cómo ejecutarlo

### MATLAB
Abre `matlab/ecuaciones_diferenciales.m` y pulsa **Run**. Resultado esperado: T(10 min) = 45.7516 °C para la taza; Euler a 1800 s con dt = 1 s: error 0.0087 °C; masa-resorte-amortiguador (m=1, c=0.5, k=4): raíces −0.25 ± 1.9843j; tanque: h(∞) = 4 m con q = 0.1 y 16 m con q = 0.2.

### Python
```bash
pip install numpy scipy sympy matplotlib control
python python/sim_ecuaciones_diferenciales.py
```
Verifica los números y vuelve a generar las gráficas y `resultados.txt` junto al script. Los resultados de referencia ya están en `python/resultados.txt`.

### Manim (opcional)
```bash
cd manim
manim -pqh escena_derivada_taza.py DerivadaTaza
```
Requiere `ffmpeg`. La escena usa solo `Text` (sin LaTeX); se renderizó el último cuadro con Manim Community 0.22.1, pero la animación completa aún no se ha exportado a video.

---

## Modelo

Ley de enfriamiento dT/dt = −(T − T_amb)/τ; calefactor τ·dy/dt + y = K·u; m·x'' + c·x' + k·x = F; tanque A·dh/dt = q − k·√h.

---

## License / Licencia
The code in this folder is MIT-licensed (see the repository root). The video and its scripts are not; all rights reserved.

El código de esta carpeta está bajo la licencia MIT del repositorio. El video y sus guiones no; todos los derechos reservados.

## English summary
Differential equations made easy: the derivative as a slope, what an ODE is, the e^(st) trick, order and linearity, and step-by-step simulation with Euler and ode45. Includes MATLAB, a verified Python simulation and diagrams.
