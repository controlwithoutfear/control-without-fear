# Construir el modelo de Simulink: lazo abierto vs lazo cerrado

No pude ejecutar MATLAB ni Simulink en esta máquina. Los números de abajo se validaron con Python (`../python/sim_lazo_abierto_vs_cerrado.py`). Los nombres de bloques de Simulink son los habituales; si algún nombre cambió en tu versión, búscalo en la biblioteca con el cuadro de búsqueda.

## Parámetros (en el espacio de trabajo o en Model Properties > Callbacks > InitFcn)
```matlab
K_nom = 1; K_real = 0.8; tau = 10; r = 1; d_val = -0.2; t_d = 60; Kp = 10;
```
Tiempo de simulación: 120 s. Solver: ode45 (variable-step) o ode4 con paso fijo de 0.01 s.

## Modelo 1 — Lazo abierto (nombre: `lazo_abierto.slx`)
1. Step "Referencia": Step time 0, Initial value 0, Final value `r`.
2. Gain "Controlador": valor `1/K_nom`.
3. Sum "Perturbación": dos entradas con signos `++`. La segunda entrada viene de un Step "Perturbación" con Step time `t_d`, Initial value 0, Final value `d_val`.
4. Transfer Fcn "Planta": numerador `[K_real]`, denominador `[tau 1]`.
5. Scope con una entrada de referencia (Mux) para ver `r` y `y`.
Conexiones: Referencia → Controlador → Sum → Planta → Scope. Referencia también al Scope.

## Modelo 2 — Lazo cerrado (nombre: `lazo_cerrado.slx`)
1. Step "Referencia" igual que arriba.
2. Sum "Comparador": signos `+-` (referencia menos salida).
3. Gain "Controlador": valor `Kp`.
4. Sum "Perturbación": signos `++`; segunda entrada del mismo Step de perturbación.
5. Transfer Fcn "Planta": igual que arriba.
6. Retroalimentación: la salida de la planta regresa a la entrada negativa del Comparador (este es el "sensor ideal"). Si quieres mostrar el sensor, agrega un bloque Gain con valor 1 con la etiqueta "Sensor".
7. Scope con `r`, `y` y `u` (la salida del Gain del controlador).

## Cómo comprobar que quedó bien (valores esperados)
| Modelo | y a los 59 s | y a los 119 s |
|---|---|---|
| Lazo abierto | 0.798 | 0.640 |
| Lazo cerrado (Kp = 10) | 0.889 | 0.871 |

Constante de tiempo en lazo cerrado: 10/(1 + 10·0.8) = 1.11 s. Si tus valores difieren, revisa los signos de los Sum y el tiempo de la perturbación.

## Captura para el video
Muestra primero el diagrama, luego la gráfica del Scope con la leyenda: referencia (ámbar), lazo abierto (rojo), lazo cerrado (verde).
