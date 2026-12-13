"""Video #3 - Números complejos para control: forma polar y plano complejo (Control Without Fear).
Objetivo: verificar con cálculo real TODOS los números del video y del script de MATLAB.
Requisitos: numpy, matplotlib.   Ejecutar:  python sim_complejos.py
Salida: resultados.txt y gráficas PNG junto a este script.
"""
import os, cmath
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(t=""):
    out.append(t); print(t)
def deg(x): return float(np.degrees(x))
def fmt(z):
    a, b = round(z.real, 4) + 0.0, round(z.imag, 4) + 0.0   # "+ 0.0" evita el "-0.0000"
    return f"{a:.4f} {'+' if b >= 0 else '-'} {abs(b):.4f}j"

# ---------------------------------------------------------------- 1. Dos números de ejemplo
say("== 1. Forma rectangular y forma polar ==")
z1, z2 = 3 + 4j, 1 - 1j
for n, z in (("z1", z1), ("z2", z2)):
    say(f"{n} = {fmt(z)}   |{n}| = {abs(z):.4f}   ángulo = {deg(np.angle(z)):.4f}°")
assert abs(abs(z1) - 5) < 1e-12 and abs(deg(np.angle(z1)) - 53.1301) < 1e-3
assert abs(abs(z2) - np.sqrt(2)) < 1e-12 and abs(deg(np.angle(z2)) + 45) < 1e-9
say(f"z1 + z2 = {fmt(z1 + z2)}")
say(f"z1 - z2 = {fmt(z1 - z2)}")
say(f"conj(z1) = {fmt(np.conj(z1))};  z1*conj(z1) = {(z1*np.conj(z1)).real:.1f} = |z1|^2 = {abs(z1)**2:.1f}")
p = z1 * z2; q = z1 / z2
say(f"z1 * z2 = {fmt(p)}   |z1 z2| = {abs(p):.4f}   ángulo = {deg(np.angle(p)):.4f}°")
say(f"|z1|*|z2| = {abs(z1)*abs(z2):.4f}   ángulo z1 + ángulo z2 = {deg(np.angle(z1))+deg(np.angle(z2)):.4f}°")
say(f"z1 / z2 = {fmt(q)}   |z1/z2| = {abs(q):.4f}   ángulo = {deg(np.angle(q)):.4f}°")
assert abs(p - (7 + 1j)) < 1e-12 and abs(q - (-0.5 + 3.5j)) < 1e-12
assert abs(abs(p) - abs(z1) * abs(z2)) < 1e-12
assert abs(deg(np.angle(p)) - (deg(np.angle(z1)) + deg(np.angle(z2)))) < 1e-9
assert abs(deg(np.angle(q)) - (deg(np.angle(z1)) - deg(np.angle(z2)))) < 1e-9

# ---------------------------------------------------------------- 2. Polar -> rectangular y potencias de j
say()
say("== 2. De polar a rectangular, potencias de j ==")
z = cmath.rect(2, np.radians(30))
say(f"2∠30° = {fmt(z)}   (2cos30° = {2*np.cos(np.radians(30)):.4f}, 2sen30° = {2*np.sin(np.radians(30)):.4f})")
for k in range(1, 5):
    say(f"j^{k} = {fmt(1j**k)}")
say(f"(1+j)^2 = {fmt((1+1j)**2)}")
zq = -1 + 1j
say(f"Cuidado con el cuadrante: z = -1 + 1j  ->  atan(b/a) = {deg(np.arctan(1/-1)):.1f}° (MAL),  atan2(b,a) = {deg(np.arctan2(1,-1)):.1f}° (BIEN), |z| = {abs(zq):.4f}")
assert abs(deg(np.arctan2(1, -1)) - 135) < 1e-9

# ---------------------------------------------------------------- 3. Euler
say()
say("== 3. Fórmula de Euler: e^{jθ} = cos θ + j sen θ ==")
for name, th in (("0°", 0), ("45°", np.pi/4), ("90°", np.pi/2), ("180°", np.pi)):
    e = np.exp(1j * th)
    say(f"e^(j·{name}) = {fmt(np.round(e, 12))}   |.| = {abs(e):.4f}")
assert abs(np.exp(1j*np.pi) + 1) < 1e-12 and abs(np.exp(1j*np.pi/2) - 1j) < 1e-12

# ---------------------------------------------------------------- 4. Raíces complejas
say()
say("== 4. Raíces complejas de polinomios con coeficientes reales ==")
r2 = np.roots([1, 2, 5]); r3 = np.roots([1, 3, 7, 5])
say(f"s^2 + 2s + 5      -> {[fmt(complex(np.round(x, 6))) for x in r2]}")
say(f"s^3 + 3s^2 + 7s + 5 -> {[fmt(complex(np.round(x, 6))) for x in sorted(r3, key=lambda c: (c.imag, c.real))]}  (siempre en pares conjugados)")
assert np.allclose(sorted(r2, key=lambda c: c.imag), [-1 - 2j, -1 + 2j])
for x in r2:
    say(f"  raíz {fmt(complex(np.round(x, 6)))}: |s| = {abs(x):.4f}, ángulo = {deg(np.angle(x)):.2f}°, parte real = {x.real:.1f}, parte imaginaria = {x.imag:.1f}")
t1 = 1.0
e1 = np.exp((-1 + 2j) * t1)
say(f"e^((-1+2j)t) en t = 1:  e^-1 (cos2 + j sen2) = {np.exp(-1)*np.cos(2):.4f} + {np.exp(-1)*np.sin(2):.4f}j   (numpy: {fmt(e1)})")
assert abs(e1 - np.exp(-1) * (np.cos(2) + 1j * np.sin(2))) < 1e-12
T = 2 * np.pi / 2
say(f"Periodo de la oscilación = 2π/2 = {T:.4f} s;  envolvente e^(-t) en t = {T:.4f}: {np.exp(-T):.4f}")
t = np.linspace(0, 6, 1201)
x_t = np.exp(-t) * np.cos(2 * t)
say(f"Suma del par conjugado = 2·Re = 2e^-t cos 2t (real). Primer cruce por cero en t = π/4 = {np.pi/4:.4f} s")
assert np.allclose((np.exp((-1 + 2j) * t) + np.exp((-1 - 2j) * t)).imag, 0, atol=1e-12)

# ---------------------------------------------------------------- 5. Un número complejo = magnitud y fase (RC)
say()
say("== 5. Ejemplo: 1/(1 + jω) = magnitud y fase (solo aritmética compleja; el significado físico llega en el video #32) ==")
say("   ω      |.|      ángulo")
for w in (0.1, 1, 10):
    g = 1 / (1 + 1j * w)
    say(f"{w:5.1f}  {abs(g):.4f}  {deg(np.angle(g)):8.2f}°     (1/(1+jω) = {fmt(g)})")
g1 = 1 / (1 + 1j)
assert abs(g1 - (0.5 - 0.5j)) < 1e-12 and abs(abs(g1) - 1 / np.sqrt(2)) < 1e-12 and abs(deg(np.angle(g1)) + 45) < 1e-9

with open(os.path.join(HERE, "resultados.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")

# ---------------------------------------------------------------- Gráficas
BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"
def style(ax):
    ax.set_facecolor(BG); [s.set_color(GRY) for s in ax.spines.values()]
    ax.tick_params(colors=GRY); ax.xaxis.label.set_color(FG); ax.yaxis.label.set_color(FG)
    ax.title.set_color(FG); ax.grid(color=GRY, alpha=.2)

fig, ax = plt.subplots(figsize=(7.5, 7.5), dpi=160, facecolor=BG); style(ax)
for z, c, n in ((z1, BLUE, "z1 = 3 + 4j"), (z2, AMB, "z2 = 1 − 1j"), (p, GRN, "z1·z2 = 7 + 1j")):
    ax.annotate("", xy=(z.real, z.imag), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=3))
    ax.text(z.real + 0.15, z.imag + 0.2, n, color=c, fontsize=13)
ax.axhline(0, color=GRY, lw=1); ax.axvline(0, color=GRY, lw=1)
ax.set_xlim(-1, 8); ax.set_ylim(-2, 6); ax.set_aspect("equal")
ax.set_xlabel("parte real"); ax.set_ylabel("parte imaginaria")
ax.set_title("Multiplicar: módulos se multiplican, ángulos se suman")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "producto_en_el_plano.png"), facecolor=BG); plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(13, 5), dpi=160, facecolor=BG, gridspec_kw=dict(width_ratios=[1.35, 1]))
ax = axs[0]; style(ax)
ax.plot(t, np.exp(-t), color=GRY, ls="--", lw=2, label="envolvente  ±e^(−t)"); ax.plot(t, -np.exp(-t), color=GRY, ls="--", lw=2)
ax.plot(t, x_t, color=BLUE, lw=3, label="e^(−t)·cos(2t)  (parte real de e^((−1+2j)t))")
ax.set_xlabel("t (s)"); ax.set_ylabel("valor"); ax.set_title("Raíces −1 ± 2j: oscilación que se apaga")
ax.legend(facecolor=BG, edgecolor=GRY, labelcolor=FG, loc="upper right")
ax = axs[1]; style(ax)
zt = np.exp((-1 + 2j) * t)
ax.plot(zt.real, zt.imag, color=GRN, lw=2.5); ax.scatter([1], [0], color=AMB, s=70, zorder=5); ax.text(0.85, 0.08, "t = 0", color=AMB)
ax.set_aspect("equal"); ax.set_xlabel("parte real"); ax.set_ylabel("parte imaginaria"); ax.set_title("e^((−1+2j)t) en el plano complejo")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "oscilacion_amortiguada.png"), facecolor=BG); plt.close(fig)
print("Gráficas guardadas en", HERE)
