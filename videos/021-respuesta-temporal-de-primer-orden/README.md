# Video #021 — Respuesta Temporal de Primer Orden

**Título (ES):** Respuesta de Primer Orden y Constante de Tiempo (τ): el 63.2 % Explicado  
**Title (EN):** First-Order Response and Time Constant (τ): The 63.2% Rule Explained  
**Canal:** [Control Without Fear (@Controlwithoutfear)](https://www.youtube.com/@Controlwithoutfear)  
**Serie:** Modelado y respuesta temporal · **Nivel:** Básico · **Prerrequisitos:** #001 y los videos previos de modelado y Laplace (ver el plan del canal)  
**Siguiente:** #022

El enlace directo al video se añadirá cuando esté publicado.

---

## Qué hay en esta carpeta

| Carpeta | Contenido |
|---------|-----------|
| [`matlab/`](matlab/) | `primer_orden.m`: respuesta al escalón, 63.2 % en t = τ, efecto de τ y K, e identificación de τ y K desde datos (`datos_calentador.csv`). |
| [`simulink/`](simulink/) | Instrucciones para armar el modelo (bloques Step y Transfer Fcn) y los valores esperados. No se incluye un `.slx` precompilado. |
| [`python/`](python/) | La misma simulación con `python-control`, los datos y las gráficas de referencia, y `resultados.txt`. |
| [`manim/`](manim/) | Escena `PrimerOrden`: la curva sube y marca 63.2 % en τ. |
| [`diagrams/`](diagrams/) | Constante de tiempo, tabla de porcentajes (τ a 5τ), tres ejemplos y relación polo–velocidad (PNG y SVG). |

---

## Cómo ejecutarlo

### MATLAB
Abre `matlab/primer_orden.m` y pulsa **Run** (requiere Control System Toolbox; `datos_calentador.csv` está en la misma carpeta). Resultado esperado: valores de la respuesta en τ, 2τ, 3τ, 4τ y 5τ de 63.2, 86.5, 95.0, 98.2 y 99.3 % del cambio final.

### Simulink
Sigue [`simulink/simulink_instrucciones.md`](simulink/simulink_instrucciones.md). Valores esperados: 0.393, 0.632, 0.865, 0.950, 0.982 y 0.993 (con K = 1, a t = 0.5τ, τ, 2τ, 3τ, 4τ, 5τ; ver el archivo).

### Python
```bash
pip install numpy matplotlib control
python python/sim_primer_orden.py
```
Verifica los números y vuelve a generar las gráficas (`python/`) y los diagramas 01 y 04 (`diagrams/`). Los resultados de referencia están en `python/resultados.txt`.

### Manim (opcional)
```bash
cd manim
manim -pqh escena_primer_orden.py PrimerOrden
```
Nota: la escena sigue la API de Manim Community pero aún no se ha renderizado.

---

## Modelo

τ·dy/dt + y = K·u, con función de transferencia G(s) = K/(τs + 1) y polo en s = −1/τ. Respuesta al escalón de amplitud A: y(t) = K·A·(1 − e^(−t/τ)). A t = τ la salida recorre 63.2 % del cambio total; 5τ ≈ 99.3 %. Tiempo de subida (10–90 %) ≈ 2.197τ; asentamiento al 2 % ≈ 3.912τ.

---

## License / Licencia
The code in this folder is MIT-licensed (see the repository root). The video and its scripts are not; all rights reserved.

El código de esta carpeta está bajo la licencia MIT del repositorio. El video y sus guiones no; todos los derechos reservados.

## English summary
Step response of a first-order system G(s)=K/(τs+1): at t=τ the output reaches 63.2 % of its total change, 99.3 % at 5τ. Includes MATLAB, Simulink instructions, a python-control simulation (with parameter identification from data), a Manim scene (not yet rendered) and diagrams. Run `python python/sim_primer_orden.py`.
