# Video #001 — ¿Qué es un Sistema de Control?

**Título (ES):** ¿Qué es un Sistema de Control? Lazo Abierto vs Lazo Cerrado (Paso a Paso)  
**Título (EN):** What Is a Control System? Open Loop vs Closed Loop (Step by Step)  
**Canal:** [Control Without Fear (@Controlwithoutfear)](https://www.youtube.com/@Controlwithoutfear)  
**Serie:** Fundamentos · **Nivel:** Básico · **Prerrequisitos:** ninguno  
**Siguiente:** #002 Álgebra esencial para control

El enlace directo al video se añadirá cuando esté publicado.

---

## Qué hay en esta carpeta

| Carpeta | Contenido |
|---------|-----------|
| [`matlab/`](matlab/) | Script `lazo_abierto_vs_cerrado.m`: compara lazo abierto y lazo cerrado en una planta de primer orden. |
| [`simulink/`](simulink/) | Instrucciones paso a paso para armar `lazo_abierto.slx` y `lazo_cerrado.slx` (no se incluye un `.slx` precompilado). |
| [`python/`](python/) | La misma simulación con `python-control`, más las gráficas de referencia. |
| [`manim/`](manim/) | Escena que anima el paso de lazo abierto a lazo cerrado. |
| [`diagrams/`](diagrams/) | Diagramas de bloques (SVG y PNG): lazo abierto, lazo cerrado y ejemplos cotidianos. |

---

## Cómo ejecutarlo

### MATLAB

Abre `matlab/lazo_abierto_vs_cerrado.m` y pulsa **Run**. Necesitas Control System Toolbox (`tf`, `feedback`, `lsim`). Resultado esperado en la consola:

```
Lazo abierto : antes 0.80  despues 0.64
Lazo cerrado : antes 0.889 despues 0.871
```

(Valores aproximados; la constante de tiempo en lazo cerrado es 10/(1 + 10·0.8) = 1.11 s.)

### Simulink

Sigue [`simulink/simulink_instrucciones.md`](simulink/simulink_instrucciones.md). Tiempo de simulación: 120 s. Comprueba `y` a los 59 s y a los 119 s con la tabla de ese archivo.

### Python

```bash
pip install numpy matplotlib control
python python/sim_lazo_abierto_vs_cerrado.py
```

El script verifica los valores en estado estacionario y vuelve a generar `comparacion_lazo_abierto_cerrado.png` y `senal_de_control.png` en la misma carpeta.

### Manim (opcional)

```bash
cd manim
manim -pqh escena_lazo_cerrado.py LazoAbiertoACerrado
```

---

## Modelo

Planta de primer orden G(s) = K/(τs + 1), con el diseñador suponiendo K = 1 y la planta real en K = 0.8, τ = 10 s. Referencia r = 1. Perturbación d = −0.2 a los 60 s (sumada a la entrada de la planta). En lazo abierto, u = r / K_nom. En lazo cerrado, control proporcional u = Kp (r − y) con Kp = 10.

---

## License / Licencia

The code in this folder is MIT-licensed (see the repository root). The YouTube video and its scripts are not; all rights reserved.

El código de esta carpeta está bajo la licencia MIT del repositorio. El video y sus guiones no; todos los derechos reservados.

---

# Video #001 — What Is a Control System? (English)

This episode introduces what a control system is, contrasts open-loop and closed-loop behavior, and walks through the seven block-diagram elements (reference, error, controller, actuator, plant, sensor, and disturbance) with everyday examples. Run the MATLAB script, follow the Simulink build notes, or execute the Python simulation as described above. Expected numbers: open loop 0.80 → 0.64; closed loop 0.889 → 0.871.
