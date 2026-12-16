"""Video #2 - Álgebra esencial para control: despejar, polinomios y raíces (Control Without Fear).
Objetivo: verificar con cálculo real TODOS los números que se muestran en el video y en el script de MATLAB.
Requisitos: numpy, matplotlib, sympy.   Ejecutar desde cualquier carpeta:  python sim_algebra.py
Salida: resultados.txt y dos gráficas PNG junto a este script.
Errores posibles: si falta una librería, ejecuta  pip install numpy matplotlib sympy
"""
import os
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(txt=""):
    out.append(txt); print(txt)

# ---------------------------------------------------------------- 1. Despejar
say("== 1. Despejar una incógnita ==")
y, r, Kp, K = sp.symbols("y r K_p K")
sol = sp.solve(sp.Eq(y, Kp * K * (r - y)), y)[0]           # y = Kp*K*(r - y)
say(f"Lazo cerrado proporcional con planta de ganancia K: y = {sp.simplify(sol)}")
y_ss = float(sol.subs({Kp: 10, K: 0.8, r: 1}))
e_ss = 1 - y_ss
say(f"Con K = 0.8, Kp = 10, r = 1:  y = {y_ss:.4f}   error e = r - y = {e_ss:.4f}")
assert abs(y_ss - 8 / 9) < 1e-12                             # coincide con 0.889 del Video #1

K_c, T_amb, T_set = 0.2, 20.0, 30.0                          # cuarto: 0.2 °C por cada 1 % de calefactor
u_needed = (T_set - T_amb) / K_c
say(f"Calefactor necesario: u = (T_set - T_amb)/K = ({T_set:.0f} - {T_amb:.0f})/{K_c} = {u_needed:.1f} %")
assert abs(u_needed - 50.0) < 1e-12

# ---------------------------------------------------------------- 2. Polinomios
say()
say("== 2. Polinomios ==")
p1 = np.convolve([1, 1], [1, 2])                             # (s+1)(s+2)
p2 = np.convolve([1, 1], [1, 2, 5])                          # (s+1)(s^2+2s+5)
say(f"(s+1)(s+2)          -> coeficientes {p1.tolist()}")
say(f"(s+1)(s^2+2s+5)     -> coeficientes {p2.tolist()}")
p3 = np.array([1, 6, 11, 6])
say(f"p(s)=s^3+6s^2+11s+6 -> p(2) = {np.polyval(p3, 2):.0f}  (a mano: 8+24+22+6 = 60)")
assert np.polyval(p3, 2) == 60
q, rem = np.polydiv(p3, [1, 1])
say(f"Dividir p(s) entre (s+1): cociente {q.tolist()}, residuo {rem.tolist()}")
assert np.allclose(rem, 0)
say(f"Raíces de s^2+5s+6 : {np.round(np.sort(np.roots(q)), 4).tolist()}")
say(f"Raíces de p(s)      : {np.round(np.sort(np.roots(p3).real), 4).tolist()}")
assert np.allclose(np.sort(np.roots(p3).real), [-3, -2, -1])

s = sp.symbols("s")
frac = sp.together(1 / (s + 1) + 1 / (s + 2))
say(f"1/(s+1) + 1/(s+2) = {sp.factor(frac)}   (a s=1 vale {float(frac.subs(s, 1)):.4f} = 5/6 = {5/6:.4f})")
assert sp.simplify(frac - (2 * s + 3) / ((s + 1) * (s + 2))) == 0

# ---------------------------------------------------------------- 3. Cuadrática
say()
say("== 3. Ecuación cuadrática a s^2 + b s + c = 0: tres casos del discriminante D = b^2 - 4ac ==")
casos = [("s^2+3s+2", [1, 3, 2]), ("s^2+2s+1", [1, 2, 1]), ("s^2+2s+5", [1, 2, 5])]
for nombre, c in casos:
    a_, b_, c_ = c
    D = b_ ** 2 - 4 * a_ * c_
    rts = np.roots(c)
    say(f"{nombre:9s} D = {D:3d}  raíces = {np.round(rts, 4).tolist()}  "
        f"suma = {np.sum(rts).real:.1f} (=-b/a={-b_/a_:.1f})  producto = {np.prod(rts).real:.1f} (=c/a={c_/a_:.1f})")
    assert abs(np.sum(rts).real - (-b_ / a_)) < 1e-9 and abs(np.prod(rts).real - c_ / a_) < 1e-9

# ---------------------------------------------------------------- 4. Familia s^2 + 2s + K
say()
say("== 4. Cómo se mueven las raíces de s^2 + 2s + K cuando cambia K (solo álgebra) ==")
say("   K     D=4-4K    raíces")
for Kv in [0.5, 1, 2, 5, 10]:
    rts = np.roots([1, 2, Kv])
    rts = rts[np.argsort(rts.imag)] if np.iscomplexobj(rts) else np.sort(rts)
    say(f"{Kv:5.1f}  {4-4*Kv:7.1f}    {np.round(rts, 4).tolist()}")
r05 = np.sort(np.roots([1, 2, 0.5]).real)
assert np.allclose(r05, [-1 - np.sqrt(0.5), -1 + np.sqrt(0.5)])
say(f"Para K = 0.5: -1 ± sqrt(0.5) = {-1-np.sqrt(0.5):.4f} y {-1+np.sqrt(0.5):.4f}")
say(f"Para K = 5 : -1 ± 2j (parte real -1 constante mientras K > 1)")

with open(os.path.join(HERE, "resultados.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")

# ---------------------------------------------------------------- Gráficas (identidad visual del canal)
BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"
def style(ax):
    ax.set_facecolor(BG); [sp_.set_color(GRY) for sp_ in ax.spines.values()]
    ax.tick_params(colors=GRY); ax.xaxis.label.set_color(FG); ax.yaxis.label.set_color(FG)
    ax.title.set_color(FG); ax.grid(color=GRY, alpha=.2)

fig, axs = plt.subplots(1, 3, figsize=(13, 4.4), dpi=160, facecolor=BG)
x = np.linspace(-4, 2, 400)
for ax, (nombre, c), col in zip(axs, casos, [GRN, AMB, BLUE]):
    style(ax); ax.plot(x, np.polyval(c, x), color=col, lw=3); ax.axhline(0, color=GRY, lw=1)
    rr = np.roots(c); real = rr[np.abs(rr.imag) < 1e-9].real
    ax.scatter(real, np.zeros_like(real), s=120, color=RED, zorder=5)
    ax.set_ylim(-1.5, 8); ax.set_title(f"{nombre}   D = {c[1]**2-4*c[0]*c[2]}")
    ax.set_xlabel("s")
axs[0].text(-2.4, 7.0, "2 raíces reales", color=FG); axs[1].text(-2.4, 7.0, "1 raíz doble", color=FG)
axs[2].text(-2.4, 6.6, "no cruza el eje:\nraíces complejas", color=FG)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "tres_casos_discriminante.png"), facecolor=BG); plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5.2), dpi=160, facecolor=BG); style(ax)
Ks = np.linspace(0.0, 10, 400)
re, im = [], []
for Kv in Ks:
    for z in np.roots([1, 2, Kv]):
        re.append(z.real); im.append(z.imag)
ax.scatter(re, im, s=6, color=BLUE)
for Kv in [0.5, 1, 2, 5, 10]:
    for z in np.roots([1, 2, Kv]):
        ax.scatter(z.real, z.imag, s=90, color=AMB, zorder=5)
    zz = np.roots([1, 2, Kv])[0]; ax.annotate(f"K={Kv:g}", (zz.real, abs(zz.imag) + 0.25 if zz.imag != 0 else 0.25), color=AMB, ha="center")
ax.axhline(0, color=GRY, lw=1); ax.axvline(0, color=GRY, lw=1)
ax.set_xlabel("parte real"); ax.set_ylabel("parte imaginaria"); ax.set_xlim(-2.4, 0.4)
ax.set_title("Raíces de s² + 2s + K cuando K va de 0 a 10")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "raices_segun_K.png"), facecolor=BG); plt.close(fig)
print("Gráficas guardadas en", HERE)
