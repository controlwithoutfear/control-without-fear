# Construir el modelo de Simulink: respuesta de primer orden (video #21)

No pude ejecutar MATLAB ni Simulink en esta máquina. Los valores esperados de abajo se validaron con Python (`sim/sim_primer_orden.py`). Si el nombre de un bloque cambió en tu versión, búscalo en la biblioteca con el cuadro de búsqueda.

## Parámetros (InitFcn del modelo o espacio de trabajo)
```matlab
K = 1; tau = 10; A = 1;   % ganancia, constante de tiempo, amplitud del escalón
```
Tiempo de simulación: 60 s. Solver: ode45, Max step size 0.05.

## Modelo (nombre: `primer_orden.slx`) — dos formas del mismo sistema
**Ruta 1: función de transferencia**
1. Step: Step time 0, Initial value 0, Final value `A`.
2. Transfer Fcn: numerador `[K]`, denominador `[tau 1]`.
3. Scope (o To Workspace) conectado a la salida.

**Ruta 2: la ecuación diferencial con un integrador** (para ver de dónde sale el modelo)
1. Del mismo Step, un Gain con valor `K`.
2. Sum con signos `+-`: entrada 1 = `K·u`, entrada 2 = la salida y (realimentación).
3. Gain con valor `1/tau`.
4. Integrator con condición inicial 0. Su salida es y.
Esta ruta implementa  dy/dt = (K·u − y)/tau.

Conecta las salidas de las dos rutas a un Mux y al Scope. Las dos curvas deben quedar encimadas.

## Valores esperados (K = 1, tau = 10, A = 1)
| Tiempo | Salida |
|---|---|
| 5 s (0.5 tau) | 0.393 |
| 10 s (tau) | 0.632 |
| 20 s (2 tau) | 0.865 |
| 30 s (3 tau) | 0.950 |
| 40 s (4 tau) | 0.982 |
| 50 s (5 tau) | 0.993 |

Con `stepinfo` sobre los datos exportados (`stepinfo(yout, tout)`): tiempo de subida 10–90 % ≈ 21.97 s y tiempo de asentamiento al 2 % ≈ 39.1 s.

## Experimentos para el video
1. Cambia `tau` a 5 y 20: la forma es igual, solo cambia la rapidez.
2. Cambia `K` a 0.5 y 2: cambia el valor final, no la rapidez.
3. Cambia `A` a 2: todo se multiplica por 2 (linealidad).

## Resultado esperado de la comprobación
La curva de la Ruta 1 y la de la Ruta 2 coinciden y pasan por 0.632 en t = 10 s. Si no coinciden, revisa el signo de la realimentación y el valor de `1/tau`.
