"""Video #3 - El código paso a paso (Control Without Fear).
Comprueba con la computadora lo que hicimos a mano en el video:
módulo y ángulo, el producto en forma polar y las raíces -1 ± 2j.
Requisitos: numpy, matplotlib.   Ejecutar:  python codigo_paso_a_paso.py
Salida: imprime los resultados y guarda codigo_paso_a_paso.png
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")  # guarda la figura sin abrir ventana
import matplotlib.pyplot as plt

# Colores y estilo oscuro del canal (opcional: puedes quitarlo)
BG, FG, BLUE, AMB, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#94A3B8"
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "axes.edgecolor": GRY,
    "text.color": FG, "axes.labelcolor": FG, "axes.titlecolor": FG,
    "xtick.color": GRY, "ytick.color": GRY,
    "axes.grid": True, "grid.color": GRY, "grid.alpha": 0.2, "font.size": 15,
})

# ---- 1) Dos números complejos: módulo y ángulo ----
z1 = 3 + 4j          # en Python la j se escribe 1j
z2 = 1 - 1j
modulo = abs(z1)
angulo = np.degrees(np.angle(z1))
print(f"|z1| = {modulo:.2f}   ángulo = {angulo:.2f}°")

# ---- 2) Multiplicar: módulos ×, ángulos + ----
p = z1 * z2
print(f"z1·z2 = {p.real:.0f} + {p.imag:.0f}j")
assert np.isclose(abs(p), abs(z1) * abs(z2))
assert np.isclose(np.angle(p), np.angle(z1) + np.angle(z2))
print("módulos × y ángulos +: se cumple")

# ---- 3) Las raíces de s^2 + 2s + 5 = 0 ----
raices = np.roots([1, 2, 5])
print("raíces:", np.round(raices, 4))

# ---- 4) Qué hace la raíz -1 + 2j en el tiempo ----
s = raices[0]
t = np.linspace(0, 6, 601)
z = np.exp(s * t)        # e^((-1+2j)t): gira y se encoge
y = z.real               # parte real: e^(-t)·cos(2t)
env = np.exp(-t)         # envolvente: cuánto se apaga

# ---- 5) La gráfica ----
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(t, y, color=BLUE, lw=3, label="e^(−t)·cos(2t)")
ax.plot(t, env, "--", color=AMB, label="envolvente")
ax.plot(t, -env, "--", color=AMB)
ax.set_xlabel("t (s)")
ax.set_title("Raíces −1 ± 2j: oscila y se apaga")
ax.legend(facecolor=BG, edgecolor=GRY, labelcolor=FG)
fig.savefig("codigo_paso_a_paso.png", dpi=150)
