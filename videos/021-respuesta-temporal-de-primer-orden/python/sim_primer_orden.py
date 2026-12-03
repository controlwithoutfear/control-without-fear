"""Video #21 - Respuesta temporal de primer orden (Control Without Fear).
Valida con python-control los números del video: 63.2 %, 86.5 %, 95 %, 98.2 %, 99.3 %, tiempos de subida y asentamiento,
los tres ejemplos (circuito RC, calentador de agua, tanque) y la identificación de K y tau desde datos con ruido.
Requisitos: numpy, matplotlib, control. Ejecutar desde la carpeta del video: python sim/sim_primer_orden.py
Salidas: sim/resultados.txt y gráficas PNG en sim/ y diagrams/."""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import control as ct

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
BG,FG,BLUE,AMB,GRN,RED,GRY = "#0B1F3A","#F8FAFC","#2F80ED","#F5A623","#2EB67D","#E5484D","#94A3B8"
out = []
def y_at(sys, times):
    """Respuesta al escalón unitario evaluada en los instantes dados (interpolando una simulación fina)."""
    T = np.linspace(0, max(times), 40001)
    _, yy = ct.step_response(sys, T)
    return np.interp(times, T, np.squeeze(yy))
def log(s): out.append(s); print(s)

# ---------- 1. Porcentajes clave ----------
K, tau = 1.0, 10.0
G = ct.tf([K], [tau, 1])
log("== 1. Porcentaje de la respuesta al escalón (K=1, tau=10 s) ==")
rows = []
for n in (0.5, 1, 2, 3, 4, 5):
    t = n * tau
    y = float(y_at(G, [t])[0])
    teor = 1 - np.exp(-n)
    assert abs(y - teor) < 1e-6
    rows.append((n, 100 * y)); log(f"t = {n} tau  ->  {100*y:.2f} %")
assert abs(rows[1][1] - 63.21) < 0.01 and abs(rows[2][1] - 86.47) < 0.01 and abs(rows[3][1] - 95.02) < 0.01

# ---------- 2. Tiempos de subida y asentamiento ----------
t = np.linspace(0, 80, 80001)
_, y = ct.step_response(G, t)
info = ct.step_info(G, T=t)
log("\n== 2. step_info ==")
log(f"Tiempo de subida 10-90 %: {info['RiseTime']:.3f} s (teoría 2.197 tau = {2.1972*tau:.3f} s)")
log(f"Tiempo de asentamiento 2 %: {info['SettlingTime']:.3f} s (teoría 3.912 tau = {3.912*tau:.3f} s)")
assert abs(info["RiseTime"] - tau*np.log(9)) < 0.01 and abs(info["SettlingTime"] - tau*np.log(50)) < 0.02
# pendiente inicial = K/tau
dy0 = (float(np.squeeze(y)[1]) - float(np.squeeze(y)[0])) / (t[1] - t[0])
log(f"Pendiente inicial: {dy0:.4f} (teoría K/tau = {K/tau:.4f})")
assert abs(dy0 - K/tau) < 1e-3
log(f"Polo en s = {ct.poles(G)[0].real:.3f} (teoría -1/tau = {-1/tau:.3f})")

# ---------- 3. Ejemplos del video ----------
log("\n== 3. Ejemplos ==")
# RC: R=10 kOhm, C=100 uF -> tau = 1 s, entrada 5 V
Rr, Cc, V = 10e3, 100e-6, 5.0
tau_rc = Rr*Cc
v = lambda tt: V*(1-np.exp(-tt/tau_rc))
log(f"RC: tau = {tau_rc:.2f} s; v(1 s) = {v(1):.2f} V; v(3 s) = {v(3):.2f} V; v(5 s) = {v(5):.3f} V")
assert abs(v(1)-3.16) < 0.01 and abs(v(3)-4.75) < 0.01
# Calentador de agua: 20 -> 50 C con 60 % de potencia, tau = 40 s
y0, dY, u, tau_h = 20.0, 30.0, 60.0, 40.0
K_h = dY/u
Gh = ct.tf([K_h], [tau_h, 1])
yy = u*y_at(Gh, [tau_h, 100.0]) + y0
log(f"Calentador: K = {K_h:.2f} C/%; T(tau=40 s) = {yy[0]:.2f} C (teoría {y0+0.6321*dY:.2f}); T(100 s) = {yy[1]:.2f} C")
assert abs(yy[0]-38.96) < 0.01 and abs(yy[1]-47.54) < 0.01
# Tanque: A = 2 m2, R = 30 s/m2, q = 0.01 m3/s
A, Rt, q = 2.0, 30.0, 0.01
tau_t = A*Rt; h_inf = Rt*q
ht = lambda tt: h_inf*(1-np.exp(-tt/tau_t))
log(f"Tanque: tau = A*R = {tau_t:.0f} s; h_final = {h_inf:.2f} m; h(180 s) = {ht(180):.3f} m ({100*ht(180)/h_inf:.1f} %)")
assert abs(ht(180)-0.285) < 0.001

# ---------- 4. Identificación con datos con ruido ----------
log("\n== 4. Identificación (datos sintéticos con ruido, semilla fija) ==")
rng = np.random.default_rng(21)
ts = np.arange(0, 251, 5.0)
y_true = y0 + dY*(1-np.exp(-ts/tau_h))
y_meas = y_true + rng.normal(0, 0.3, ts.size)
np.savetxt(os.path.join(HERE, "datos_calentador.csv"), np.column_stack([ts, y_meas]), delimiter=",", header="t_s,T_C", comments="", fmt="%.4f")
y_final = y_meas[ts >= 200].mean()                  # promedio del final como valor estacionario
Dy = y_final - y0
K_est = Dy/u
level = y0 + 0.632*Dy
i = np.argmax(y_meas >= level)
tau_63 = np.interp(level, [y_meas[i-1], y_meas[i]], [ts[i-1], ts[i]])
mask = (ts > 0) & (ts <= 100)
z = np.log(1 - (y_meas[mask]-y0)/Dy)
slope = np.polyfit(ts[mask], z, 1)[0]
tau_log = -1/slope
log(f"Valor final medido: {y_final:.2f} C; K estimada: {K_est:.3f} C/% (verdadera {K_h:.3f})")
log(f"tau por 63.2 %: {tau_63:.1f} s; tau por regresión log: {tau_log:.1f} s (verdadera {tau_h:.0f} s)")
assert abs(K_est-K_h)/K_h < 0.03 and abs(tau_63-tau_h)/tau_h < 0.12 and abs(tau_log-tau_h)/tau_h < 0.12
open(os.path.join(HERE, "resultados.txt"), "w", encoding="utf-8").write("\n".join(out)+"\n")

# ---------- Gráficas ----------
def style(ax):
    ax.set_facecolor(BG); [s.set_color(GRY) for s in ax.spines.values()]
    ax.tick_params(colors=GRY); ax.xaxis.label.set_color(FG); ax.yaxis.label.set_color(FG)
    ax.title.set_color(FG); ax.grid(color=GRY, alpha=.2)
def newfig(w=12, h=6.75):
    fig, ax = plt.subplots(figsize=(w, h), dpi=160, facecolor=BG); style(ax); return fig, ax

# 4a. Respuesta anotada (diagrama 1)
fig, ax = newfig()
tt = np.linspace(0, 55, 1000); yy = 1 - np.exp(-tt/tau)
ax.plot(tt, yy, color=GRN, lw=4, label="y(t) = K (1 − e^(−t/τ))")
ax.axhline(1, color=AMB, ls="--", lw=2); ax.text(1, 1.02, "Valor final = K · A", color=AMB, fontsize=14)
ax.plot(tt[:200], tt[:200]/tau, color=RED, lw=2.5, ls="--"); ax.text(14, 0.28, "Pendiente inicial\n= K · A / τ", color=RED, fontsize=14)
for n, lab in [(1, "63.2 %"), (2, "86.5 %"), (3, "95.0 %"), (4, "98.2 %"), (5, "99.3 %")]:
    yv = 1 - np.exp(-n)
    ax.plot([n*tau, n*tau], [0, yv], color=GRY, ls=":", lw=1.5); ax.plot([0, n*tau], [yv, yv], color=GRY, ls=":", lw=1.5)
    ax.scatter([n*tau], [yv], color=AMB, s=90, zorder=5)
    ax.text(n*tau+0.8, yv-0.07 if n < 3 else yv-0.09, f"{n}τ → {lab}", color=FG, fontsize=13)
ax.set_xticks([0, 10, 20, 30, 40, 50]); ax.set_xticklabels(["0", "τ", "2τ", "3τ", "4τ", "5τ"])
ax.set_ylim(0, 1.12); ax.set_xlim(0, 60); ax.set_xlabel("Tiempo"); ax.set_ylabel("Salida (fracción del valor final)")
ax.set_title("Respuesta al escalón de un sistema de primer orden", fontsize=18)
fig.tight_layout(); fig.savefig(os.path.join(ROOT, "diagrams", "01_constante_de_tiempo.png"), facecolor=BG); plt.close(fig)

# 4b. Efecto de tau y de K
fig, axs = plt.subplots(1, 2, figsize=(12, 5), dpi=160, facecolor=BG)
for a in axs: style(a)
tt = np.linspace(0, 60, 600)
for tv, c in [(5, GRN), (10, BLUE), (20, AMB)]:
    axs[0].plot(tt, 1-np.exp(-tt/tv), color=c, lw=3, label=f"τ = {tv} s")
    axs[0].scatter([tv], [1-np.exp(-1)], color=c, s=60, zorder=5)
axs[0].axhline(0.632, color=GRY, ls=":"); axs[0].set_title("Cambia τ: cambia la rapidez, no el valor final"); axs[0].set_xlabel("Tiempo (s)"); axs[0].set_ylabel("y(t) con K = 1")
for kv, c in [(0.5, GRN), (1, BLUE), (2, AMB)]:
    axs[1].plot(tt, kv*(1-np.exp(-tt/10)), color=c, lw=3, label=f"K = {kv}")
axs[1].set_title("Cambia K: cambia el valor final, no la rapidez"); axs[1].set_xlabel("Tiempo (s)"); axs[1].set_ylabel("y(t) con τ = 10 s")
for a in axs: a.legend(facecolor=BG, edgecolor=GRY, labelcolor=FG, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "efecto_tau_y_K.png"), facecolor=BG); plt.close(fig)

# 4c. Identificación
fig, ax = newfig(10, 5.6)
ax.scatter(ts, y_meas, color=FG, s=28, label="Datos medidos (con ruido)")
tf_ = np.linspace(0, 250, 500)
ax.plot(tf_, y0 + Dy*(1-np.exp(-tf_/tau_63)), color=GRN, lw=3, label=f"Ajuste: τ = {tau_63:.1f} s (método 63.2 %)")
ax.axhline(level, color=AMB, ls="--"); ax.axvline(tau_63, color=AMB, ls="--")
ax.scatter([tau_63], [level], color=AMB, s=90, zorder=5)
ax.text(tau_63+5, y0+2, f"63.2 % del cambio\n→ t = τ", color=AMB, fontsize=13)
ax.set_xlabel("Tiempo (s)"); ax.set_ylabel("Temperatura (°C)"); ax.set_title("Identificar K y τ desde la gráfica (calentador de agua)")
ax.legend(facecolor=BG, edgecolor=GRY, labelcolor=FG, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "identificacion_calentador.png"), facecolor=BG); plt.close(fig)

# 4d. Mapa de polos y velocidad (diagrama 4)
fig, axs = plt.subplots(1, 2, figsize=(12, 5.4), dpi=160, facecolor=BG, gridspec_kw={"width_ratios": [1, 1.4]})
for a in axs: style(a)
for tv, c in [(5, GRN), (10, BLUE), (20, AMB)]:
    axs[0].scatter([-1/tv], [0], marker="x", s=220, linewidths=4, color=c, label=f"τ = {tv} s → polo en {-1/tv:.2f}")
axs[0].axvline(0, color=GRY); axs[0].axhline(0, color=GRY)
axs[0].set_xlim(-0.45, 0.1); axs[0].set_ylim(-0.2, 0.2); axs[0].set_xlabel("Parte real"); axs[0].set_ylabel("Parte imaginaria")
axs[0].set_title("Plano s: polo en −1/τ"); axs[0].legend(facecolor=BG, edgecolor=GRY, labelcolor=FG, loc="upper left", fontsize=9)
for tv, c in [(5, GRN), (10, BLUE), (20, AMB)]:
    axs[1].plot(tt, 1-np.exp(-tt/tv), color=c, lw=3, label=f"τ = {tv} s")
axs[1].set_title("Más a la izquierda = más rápido"); axs[1].set_xlabel("Tiempo (s)"); axs[1].set_ylabel("y(t)")
axs[1].legend(facecolor=BG, edgecolor=GRY, labelcolor=FG, loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(ROOT, "diagrams", "04_polo_y_velocidad.png"), facecolor=BG); plt.close(fig)
print("graficas ok")
