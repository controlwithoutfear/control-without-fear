# Video #002 — Álgebra para Control: Despejar, Polinomios y Raíces

**Título (ES):** Álgebra para Control: Despejar, Polinomios y Raíces (Paso a Paso)  
**Title (EN):** Algebra for Control Systems: Solving Equations, Polynomials and Roots (Step by Step)  
**Canal:** [Control Without Fear (@Controlwithoutfear)](https://www.youtube.com/@Controlwithoutfear)  
**Serie:** Fundamentos · **Nivel:** Básico · **Prerrequisito:** #001  
**Siguiente:** #003

[Ver el video en YouTube](https://youtu.be/yRDgJax4svQ)

---

## Qué hay en esta carpeta

| Carpeta | Contenido |
|---------|-----------|
| [`matlab/`](matlab/) | `algebra_polinomios.m`: despejar (el 0.8889 del lazo cerrado del video #1), multiplicar y dividir polinomios (`conv`, `deconv`), evaluar (`polyval`), raíces (`roots`), los tres casos del discriminante, las relaciones de Vieta y cómo se mueven las raíces de s² + 2s + K al cambiar K. No necesita toolboxes. Incluye `resultados_octave.txt` (salida de referencia en GNU Octave). |
| [`python/`](python/) | `sim_algebra.py`: la misma simulación en Python con verificación simbólica (sympy); gráficas de referencia y `resultados.txt`. |
| [`manim/`](manim/) | Escena `MapaDeRaices`: las dos raíces de s² + 2s + K se mueven al subir K de 0 a 10. |
| [`diagrams/`](diagrams/) | Despejar, raíces, factores y coeficientes, y los tres casos del discriminante (PNG y SVG). Se regeneran con `python diagrams/make_diagrams.py`. |

---

## Cómo ejecutarlo

### MATLAB / Octave
Abre `matlab/algebra_polinomios.m` y pulsa **Run** (en Octave: `octave algebra_polinomios.m`). Resultado esperado: y = 0.8889 con error 0.1111; u = 50 %; (s+1)(s+2) = [1 3 2]; p(2) = 60; las raíces de s³+6s²+11s+6 son −1, −2 y −3; para K = 5 las raíces de s² + 2s + K son −1 ± 2j.

### Python
```bash
pip install -r ../../requirements.txt
python python/sim_algebra.py
```
Comprueba los números y vuelve a generar las gráficas y `resultados.txt` junto al script. Los resultados de referencia ya están en `python/resultados.txt`.

### Manim (opcional)
```bash
cd manim
manim -pqh escena_mapa_de_raices.py MapaDeRaices
```
Requiere `ffmpeg`. La escena usa solo `Text` (sin LaTeX); se renderizó el último cuadro con Manim Community 0.22.1, pero la animación completa aún no se ha exportado a video.

---

## Ideas clave

Lo que haces de un lado de la igualdad lo haces del otro (así sale y = 8/9 = 0.8889). Una raíz es el valor de s donde el polinomio vale 0. El discriminante D = b² − 4ac dice cuántas raíces reales hay: dos si D > 0, una doble si D = 0 y un par complejo si D < 0. Por Vieta, la suma de las raíces es −b/a y su producto es c/a. Una raíz en −2 corresponde al factor (s + 2).

---

## License / Licencia
The code in this folder is MIT-licensed (see the repository root). The video and its scripts are not; all rights reserved.

El código de esta carpeta está bajo la licencia MIT del repositorio. El video y sus guiones no; todos los derechos reservados.

## English summary
Algebra for control: solving for an unknown, polynomials (multiply, divide, evaluate), roots and the quadratic formula, the three discriminant cases, Vieta's relations, and how the roots of s² + 2s + K move as K changes. Includes a MATLAB/Octave script, a verified Python simulation and diagrams.
