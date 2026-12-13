"""Video #4 - Ecuaciones diferenciales explicadas fácil (Control Without Fear).
Objetivo: verificar con cálculo real TODOS los números del video y del script de MATLAB.
Requisitos: numpy, scipy, sympy, matplotlib, control (python-control, solo para verificar el ejemplo masa-resorte).
Ejecutar:  python sim_ecuaciones_diferenciales.py        Salida: resultados.txt y PNG junto a este script.
"""
import os
import numpy as np
import sympy as sp
import control as ct
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(t=""):
    out.append(t); print(t)

# ------------------------------------------------------------ 1. Derivada = tasa de cambio
say("== 1. Derivada: tasa de cambio ==")
h = 1e-6
def dnum(f, t): return (f(t + h) - f(t - h)) / (2 * h)
d1 = dnum(lambda t: t**2, 3.0)
d2 = dnum(lambda t: np.exp(2 * t), 0.5)
d3 = dnum(np.sin, 0.0)
say(f"d/dt t^2 en t=3      : numérica {d1:.4f}   fórmula 2t = {2*3:.4f}")
say(f"d/dt e^(2t) en t=0.5 : numérica {d2:.4f}   fórmula 2e^(2t) = {2*np.exp(1):.4f}")
say(f"d/dt sen(t) en t=0   : numérica {d3:.4f}   fórmula cos(0) = 1.0000")
assert abs(d1 - 6) < 1e-5 and abs(d2 - 2 * np.e) < 1e-5 and abs(d3 - 1) < 1e-8
t_, a_ = sp.symbols("t a")
assert sp.simplify(sp.diff(sp.exp(a_ * t_), t_) - a_ * sp.exp(a_ * t_)) == 0
say("SymPy: d/dt e^(a t) = a e^(a t)  ✓")

# ------------------------------------------------------------ 2. Taza de café: dT/dt = -(T - Tamb)/tau
say()
say("== 2. Enfriamiento (Newton): dT/dt = -(T - T_amb)/tau, T(0) = 90, T_amb = 20, tau = 600 s ==")
T0, Tamb, tau = 90.0, 20.0, 600.0
Ta = lambda t: Tamb + (T0 - Tamb) * np.exp(-t / tau)
T = sp.Function("T"); tt = sp.symbols("t")
sol = sp.dsolve(sp.Eq(T(tt).diff(tt), -(T(tt) - 20) / 600), T(tt), ics={T(0): 90})
say(f"SymPy dsolve: {sol}")
assert abs(float(sol.rhs.subs(tt, 600)) - Ta(600)) < 1e-9
say(f"Pendiente inicial dT/dt(0) = -(90-20)/600 = {-(T0-Tamb)/tau:.4f} °C/s = {-(T0-Tamb)/tau*60:.1f} °C por minuto")
for tm in (0, 300, 600, 1800, 3600):
    say(f"T({tm:4d} s = {tm/60:4.1f} min) = {Ta(tm):.4f} °C")
assert abs(Ta(600) - (20 + 70 * np.exp(-1))) < 1e-12
f_ode = lambda t, y: -(y - Tamb) / tau
sn = solve_ivp(f_ode, [0, 3600], [T0], rtol=1e-10, atol=1e-10, dense_output=True)
err_rk = np.max(np.abs(sn.sol(np.linspace(0, 3600, 721))[0] - Ta(np.linspace(0, 3600, 721))))
say(f"solve_ivp (RK45) contra la fórmula: error máximo = {err_rk:.2e} °C")
def euler(f, y0, t_end, dt):
    n = int(round(t_end / dt)); y = np.zeros(n + 1); y[0] = y0
    for k in range(n): y[k + 1] = y[k] + dt * f(k * dt, y[k])
    return np.arange(n + 1) * dt, y
say("Método de Euler: T(1800 s) exacto = %.4f °C" % Ta(1800))
say("   paso dt      T_euler(1800 s)   error")
eul = {}
for dt in (300, 60, 10, 1):
    te, ye = euler(f_ode, T0, 3600, dt); eul[dt] = (te, ye)
    v = float(ye[int(round(1800 / dt))])
    say(f"{dt:7d} s      {v:12.4f}      {abs(v - Ta(1800)):.4f}")
assert abs(eul[1][1][1800] - Ta(1800)) < 0.02

# ------------------------------------------------------------ 3. Calefactor: tau y' + y = K u
say()
say("== 3. Cuarto con calefactor: tau*dy/dt + y = K*u,  K = 0.2 °C/%, tau = 100 s, u = 50 %  (y = T - T_amb) ==")
K, tau_c, u = 0.2, 100.0, 50.0
yc = lambda t: K * u * (1 - np.exp(-t / tau_c))
sc = solve_ivp(lambda t, y: (K * u - y) / tau_c, [0, 600], [0.0], rtol=1e-10, atol=1e-10, dense_output=True)
for tm in (100, 300, 500):
    say(f"y({tm} s) = {yc(tm):.4f} °C  -> T = {20 + yc(tm):.4f} °C   (solve_ivp: {sc.sol(tm)[0]:.4f})")
say(f"y(infinito) = K*u = {K*u:.1f} °C -> T final = {20 + K*u:.1f} °C")
assert abs(float(sc.sol(100)[0]) - yc(100)) < 1e-7 and abs(yc(100) - 10 * (1 - np.exp(-1))) < 1e-12
t_90 = -tau_c * np.log(0.1)
say(f"Tiempo para recorrer el 90 % del cambio: -tau ln(0.1) = {t_90:.2f} s")

# ------------------------------------------------------------ 4. Masa-resorte-amortiguador
say()
say("== 4. Masa-resorte-amortiguador: m x'' + c x' + k x = F,  m = 1 kg, c = 0.5 N·s/m, k = 4 N/m ==")
m, c, k, F = 1.0, 0.5, 4.0, 1.0
rts = np.roots([m, c, k])
say(f"Probar x = e^(st):  m s^2 + c s + k = 0  ->  raíces s = {rts[0].real:.4f} ± {abs(rts[0].imag):.4f}j")
wd = abs(rts[0].imag); sig = -rts[0].real
say(f"Frecuencia de oscilación = {wd:.4f} rad/s ; periodo = 2π/{wd:.4f} = {2*np.pi/wd:.4f} s ; decaimiento e^(-{sig:.2f} t)")
assert abs(wd - np.sqrt(k / m - (c / (2 * m)) ** 2)) < 1e-12
# respuesta libre x(0)=1, v(0)=0
xl = lambda t: np.exp(-sig * t) * (np.cos(wd * t) + sig / wd * np.sin(wd * t))
sl = solve_ivp(lambda t, y: [y[1], (-c * y[1] - k * y[0]) / m], [0, 10], [1.0, 0.0], rtol=1e-10, atol=1e-10, dense_output=True)
tg = np.linspace(0, 10, 1001)
say(f"Respuesta libre x(0)=1: fórmula analítica contra solve_ivp, error máximo = {np.max(np.abs(sl.sol(tg)[0] - xl(tg))):.2e} m")
assert np.max(np.abs(sl.sol(tg)[0] - xl(tg))) < 1e-7
# empuje F = 1 N desde t = 0
sf = solve_ivp(lambda t, y: [y[1], (F - c * y[1] - k * y[0]) / m], [0, 30], [0.0, 0.0], rtol=1e-10, atol=1e-10, dense_output=True, max_step=0.01)
tf = np.linspace(0, 30, 30001); xf = sf.sol(tf)[0]
ip = int(np.argmax(xf))
say(f"Con F = 1 N: valor final = F/k = {F/k:.4f} m ; x(30 s) = {xf[-1]:.4f} m ; pico = {xf[ip]:.4f} m en t = {tf[ip]:.2f} s")
sysm = ct.tf([F], [m, c, k]); _, xs = ct.step_response(sysm, tf)
say(f"python-control (verificación): pico = {xs.max():.4f} m ; diferencia máxima con solve_ivp = {np.max(np.abs(xs - xf)):.2e} m")
assert abs(xf[-1] - 0.25) < 5e-3 and abs(xf[ip] - xs.max()) < 1e-4 and abs(xf[ip] - 0.4183) < 5e-4

# ------------------------------------------------------------ 5. Tanque no lineal
say()
say("== 5. Tanque de nivel NO lineal: A dh/dt = q_in - k*sqrt(h),  A = 2 m², k = 0.05 m^2.5/s, h(0) = 0 ==")
A, kk = 2.0, 0.05
def tank(qin, t_end=4000):
    s_ = solve_ivp(lambda t, h: (qin - kk * np.sqrt(max(h[0], 0.0))) / A, [0, t_end], [0.0], rtol=1e-10, atol=1e-12, dense_output=True)
    return s_
for qin in (0.1, 0.2):
    s_ = tank(qin); hss = (qin / kk) ** 2
    say(f"q_in = {qin:.1f} m³/s: h(∞) = (q_in/k)² = {hss:.1f} m ; simulación h(4000 s) = {s_.sol(4000)[0]:.4f} m ; h(200 s) = {s_.sol(200)[0]:.4f} m ; h(1000 s) = {s_.sol(1000)[0]:.4f} m")
    assert abs(s_.sol(4000)[0] - hss) < 0.05 * hss
say("Con el doble de caudal, el nivel final se multiplica por 4 (no por 2): por eso es no lineal.")
say(f"Constante de tiempo linealizada alrededor de h = 4 m: tau = 2 A sqrt(h_ss)/k = {2*A*np.sqrt(4)/kk:.0f} s (se deduce en el video #9)")

with open(os.path.join(HERE, "resultados.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")

# ------------------------------------------------------------ Gráficas
BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"
def style(ax):
    ax.set_facecolor(BG); [s.set_color(GRY) for s in ax.spines.values()]
    ax.tick_params(colors=GRY); ax.xaxis.label.set_color(FG); ax.yaxis.label.set_color(FG)
    ax.title.set_color(FG); ax.grid(color=GRY, alpha=.2)
def leg(ax, **kw): ax.legend(facecolor=BG, edgecolor=GRY, labelcolor=FG, **kw)

fig, ax = plt.subplots(figsize=(10, 5.6), dpi=160, facecolor=BG); style(ax)
tg = np.linspace(0, 3600, 721)
ax.plot(tg / 60, Ta(tg), color=BLUE, lw=3.5, label="Solución exacta  T(t) = 20 + 70 e^(−t/600)")
for dt, col in ((300, RED), (60, AMB)):
    te, ye = eul[dt]; ax.plot(te / 60, ye, color=col, lw=2, marker="o", ms=3, label=f"Euler, paso {dt} s")
ax.axhline(Tamb, color=GRY, ls=":"); ax.text(50, 21, "temperatura ambiente 20 °C", color=GRY)
ax.set_xlabel("Tiempo (min)"); ax.set_ylabel("Temperatura (°C)"); ax.set_title("La taza se enfría: la ecuación diferencial y su simulación paso a paso")
leg(ax); fig.tight_layout(); fig.savefig(os.path.join(HERE, "enfriamiento_euler.png"), facecolor=BG); plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 5.2), dpi=160, facecolor=BG); style(ax)
ax.plot(tf, xf, color=BLUE, lw=3, label="Posición x(t) con F = 1 N")
ax.axhline(F / k, color=AMB, ls="--", lw=2, label="Valor final F/k = 0.25 m")
ax.plot(tf[ip], xf[ip], "o", color=RED, ms=9); ax.annotate(f"pico {xf[ip]:.3f} m en {tf[ip]:.2f} s", (tf[ip], xf[ip]), (3.0, xf[ip] - 0.005), color=RED)
ax.set_xlim(0, 20); ax.set_xlabel("Tiempo (s)"); ax.set_ylabel("Posición (m)")
ax.set_title("Masa-resorte-amortiguador: raíces −0.25 ± 1.98j  →  oscila y se asienta"); leg(ax, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "masa_resorte_amortiguador.png"), facecolor=BG); plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 5.2), dpi=160, facecolor=BG); style(ax)
tgt = np.linspace(0, 4000, 801)
for qin, col in ((0.1, GRN), (0.2, AMB)):
    s_ = tank(qin); ax.plot(tgt, s_.sol(tgt)[0], color=col, lw=3, label=f"q_in = {qin} m³/s  →  h(∞) = {(qin/kk)**2:.0f} m")
ax.axhline(8, color=GRY, ls=":"); ax.text(2500, 8.4, "si fuera lineal: 8 m", color=GRY)
ax.set_xlabel("Tiempo (s)"); ax.set_ylabel("Nivel h (m)"); ax.set_title("Tanque no lineal: el doble de caudal NO da el doble de nivel"); leg(ax, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "tanque_no_lineal.png"), facecolor=BG); plt.close(fig)
print("Gráficas guardadas en", HERE)
