# Video #003 — Números Complejos para Control: Plano Complejo y Forma Polar

**Título (ES):** Números Complejos para Control: Plano Complejo y Forma Polar (Paso a Paso)  
**Title (EN):** Complex Numbers for Control Systems: Complex Plane and Polar Form (Step by Step)  
**Canal:** [Control Without Fear (@Controlwithoutfear)](https://www.youtube.com/@Controlwithoutfear)  
**Serie:** Fundamentos · **Nivel:** Básico · **Prerrequisitos:** #001, #002  
**Siguiente:** #004

El enlace directo al video se añadirá cuando esté publicado.

---

## Qué hay en esta carpeta

| Carpeta | Contenido |
|---------|-----------|
| [`matlab/`](matlab/) | `complejos_polar.m`: suma, resta, producto y cociente de complejos, `abs`, `angle`, forma polar, `atan2` contra `atan`, la fórmula de Euler y raíces complejas de polinomios. No necesita toolboxes. Incluye `resultados_octave.txt` (salida de referencia en GNU Octave). |
| [`python/`](python/) | `sim_complejos.py`: la misma simulación en Python, verificada con `assert`; gráficas de referencia y `resultados.txt`. |
| [`manim/`](manim/) | Escena `ProductoComplejo`: multiplicar complejos en el plano (módulos se multiplican, ángulos se suman). |
| [`diagrams/`](diagrams/) | Plano complejo, forma rectangular contra polar y producto en forma polar (PNG y SVG). Se regeneran con `python diagrams/make_diagrams.py`. |

---

## Cómo ejecutarlo

### MATLAB
Abre `matlab/complejos_polar.m` y pulsa **Run**. Resultado esperado: |3+4j| = 5 con ángulo 53.1301°; (3+4j)(1−j) = 7+1j; e^(jπ) = −1; las raíces de s³+3s²+7s+5 son −1 y −1 ± 2j; 1/(1+jω) en ω = 1 vale 0.7071 con ángulo −45°.

### Python
```bash
pip install numpy matplotlib
python python/sim_complejos.py
```
Verifica los números y vuelve a generar las gráficas y `resultados.txt` junto al script. Los resultados de referencia ya están en `python/resultados.txt`.

### Manim (opcional)
```bash
cd manim
manim -pqh escena_producto_complejo.py ProductoComplejo
```
Requiere `ffmpeg`. La escena usa solo `Text` (sin LaTeX); se renderizó el último cuadro con Manim Community 0.22.1, pero la animación completa aún no se ha exportado a video.

---

## Modelo

Un complejo z = a + jb = |z|∠θ = |z|·e^(jθ). Las raíces complejas de un polinomio real vienen en pares conjugados; e^((σ+jω)t) oscila con envolvente e^(σt).

---

## License / Licencia
The code in this folder is MIT-licensed (see the repository root). The video and its scripts are not; all rights reserved.

El código de esta carpeta está bajo la licencia MIT del repositorio. El video y sus guiones no; todos los derechos reservados.

## English summary
Complex numbers for control: the complex plane, rectangular and polar form, products and quotients, Euler's formula, and complex roots. Includes a MATLAB script, a verified Python simulation and diagrams.

## El código paso a paso

`python/codigo_paso_a_paso.py` es la versión compacta (54 líneas) que se explica línea por línea en el segmento «El código paso a paso» del video. Usa los mismos números que `sim_complejos.py`: |z1| = 5.00, ángulo = 53.13°, z1·z2 = 7 + 1j y raíces −1 ± 2j.

```bash
cd python
python codigo_paso_a_paso.py
```
