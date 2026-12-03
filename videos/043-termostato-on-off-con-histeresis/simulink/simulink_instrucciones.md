# Construir el modelo de Simulink: termostato On/Off con histéresis (video #43)

No pude ejecutar MATLAB ni Simulink en esta máquina. Los valores esperados se validaron con Python (`sim/sim_histeresis.py`). Si el nombre de un bloque cambió en tu versión, búscalo en la biblioteca.

## Parámetros (InitFcn del modelo o espacio de trabajo)
```matlab
tau = 1200; K = 20; S = 22; H = 1; T0 = 18;
```
Tiempo de simulación: 10800 s (3 h). Solver: ode45 (variable-step), Max step size 5. Activa "Zero-crossing detection" (viene activo por defecto).

## Modelo (nombre: `termostato_histeresis.slx`)
1. **Consigna**: bloque Constant con valor `S`.
2. **Temperatura exterior**: bloque Step con Step time 5400, Initial value 10, Final value 5.
3. **Comparador**: Sum con signos `+-`: entrada 1 = consigna, entrada 2 = temperatura T. Su salida es el error e = S − T.
4. **Controlador On/Off con histéresis**: bloque Relay con
   - Switch on point: `H` (1)
   - Switch off point: `-H` (−1)
   - Output when on: 1
   - Output when off: 0
   El relé se enciende cuando e ≥ +1 (T ≤ 21) y se apaga cuando e ≤ −1 (T ≥ 23). Entre los dos mantiene su estado.
5. **Calefactor**: Gain con valor `K`.
6. **Cuarto** (la ecuación dT/dt = (T_ext + K·u − T)/tau):
   - Sum con tres entradas `++-`: temperatura exterior, K·u y la salida T.
   - Gain con valor `1/tau`.
   - Integrator con **Initial condition `T0`** (18). Su salida es T.
7. **Sensor**: la salida del Integrator regresa a la entrada negativa del Comparador.
8. **Scope** con tres señales (Mux): T, la consigna y la salida del Relay (u).

## Valores esperados
| Condición | Resultado |
|---|---|
| Temperatura en régimen | oscila entre 21 y 23 °C |
| Exterior 10 °C | periodo ≈ 502 s, calefactor encendido ≈ 60 % |
| Exterior 5 °C (después de 5400 s) | periodo ≈ 973 s, calefactor encendido ≈ 85 % |
| Conmutaciones en 3 h | alrededor de 31 (encendidos y apagados) |

## Notas
- El estado inicial del Relay depende de la entrada en t = 0: con T0 = 18, e = 4 y arranca encendido.
- Para ver el efecto del ruido, agrega un bloque Band-Limited White Noise (potencia pequeña, tiempo de muestreo 1 s) sumado a T antes del comparador. No uses `H = 0` exacto: puede hacer la simulación muy lenta por el cambio constante de estado; usa `H = 0.01`.
- Para ver el efecto de la banda, cambia `H` a 0.25, 0.5 y 2 y compara los periodos con la tabla de `sim/resultados.txt`.
