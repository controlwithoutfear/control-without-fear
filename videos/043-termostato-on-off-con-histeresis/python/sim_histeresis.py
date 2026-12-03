"""Video #43 - Termostato On/Off con histéresis (Control Without Fear).
Valida el comportamiento del termostato (el mismo modelo del sketch de Wokwi y del modelo de Simulink):
  cuarto de primer orden  tau dT/dt = T_ext + K*u - T,  u in {0, 1};  tau = 1200 s, K = 20 C, consigna 22 C, H = 1 C.
Comprueba con fórmulas analíticas y con python-control, y compara con la traza del sketch (wokwi/trace.csv) si existe.
Requisitos: numpy, matplotlib, control. Ejecutar desde la carpeta del video: python sim/sim_histeresis.py"""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import control as ct

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
BG,FG,BLUE,AMB,GRN,RED,GRY = "#0B1F3A","#F8FAFC","#2F80ED","#F5A623","#2EB67D","#E5484D","#94A3B8"
TAU, K, S, H = 1200.0, 20.0, 22.0, 1.0
out = []
def log(s): out.append(s); print(s)

def analytic(Text, S=S, H=H):
    """Tiempos de encendido y apagado y periodo de la oscilación en régimen."""
    Ton_eq, Toff_eq = Text + K, Text
    t_on = TAU*np.log((Ton_eq-(S-H))/(Ton_eq-(S+H)))
    t_off = TAU*np.log(((S+H)-Toff_eq)/((S-H)-Toff_eq))
    return t_on, t_off, t_on+t_off, t_on/(t_on+t_off)

def simulate(T0, hours, Text_fn, H=H, noise=0.0, dt=1.0, seed=0, S=S):
    rng = np.random.default_rng(seed)
    n = int(hours*3600/dt)
    T = np.zeros(n+1); u = np.zeros(n+1, dtype=int); T[0] = T0
    state = 0; sw = 0
    a = np.exp(-dt/TAU)
    for k in range(n):
        meas = T[k] + (rng.normal(0, noise) if noise else 0.0)
        new = state
        if meas < S-H: new = 1
        elif meas > S+H: new = 0
        elif H == 0 and meas == S: new = state
        if new != state: sw += 1
        state = new; u[k] = state
        Teq = Text_fn(k*dt) + K*state
        T[k+1] = Teq + (T[k]-Teq)*a            # solución exacta del primer orden en cada paso
    u[n] = u[n-1]
    return np.arange(n+1)*dt, T, u, sw

def stats(t, T, u, t0, t1):
    """Periodo medio y ciclo de trabajo a partir de los flancos de subida en [t0, t1)."""
    idx = np.where((t >= t0) & (t < t1))[0]
    uu = u[idx]; edges = idx[1:][(uu[1:] == 1) & (uu[:-1] == 0)]
    periods = np.diff(t[edges])
    duty = uu.mean()
    return periods.mean(), duty, len(edges), T[idx].min(), T[idx].max()

# ---------- 1. Verificación analítica de un segmento con python-control ----------
log("== 1. Un tramo con el calefactor encendido (python-control) ==")
G = ct.tf([K], [TAU, 1])
tt = np.linspace(0, 1500, 150001)
_, y = ct.step_response(G, tt)
T_on = 10 + np.squeeze(y)*1.0 + (S-H-10)*np.exp(-tt/TAU)       # parte forzada + condición inicial 21 C (desde T_ext = 10)
t_cross = tt[np.argmax(T_on >= S+H)]
t_on, t_off, per, duty = analytic(10.0)
log(f"Subir de 21 a 23 C con exterior 10 C: python-control {t_cross:.1f} s; fórmula {t_on:.1f} s")
assert abs(t_cross - t_on) < 0.5
log(f"Bajar de 23 a 21 C: fórmula {t_off:.1f} s; periodo {per:.1f} s ({per/60:.2f} min); ciclo de trabajo {100*duty:.1f} %; {3600/per:.2f} ciclos/hora")

# ---------- 2. Escenario principal: exterior 10 C, y a la hora y media baja a 5 C ----------
Text_fn = lambda tt: 10.0 if tt < 5400 else 5.0
t, T, u, sw = simulate(18.0, 3.0, Text_fn)
p1, d1, n1, mn1, mx1 = stats(t, T, u, 1800, 5400)
p2, d2, n2, mn2, mx2 = stats(t, T, u, 7200, 10800)
a1, a2 = analytic(10.0), analytic(5.0)
log("\n== 2. Simulación de 3 h (dt = 1 s) ==")
log(f"Fase 1 (exterior 10 C): periodo {p1:.0f} s (fórmula {a1[2]:.0f} s), ciclo de trabajo {100*d1:.1f} % (fórmula {100*a1[3]:.1f} %), T entre {mn1:.2f} y {mx1:.2f} C")
log(f"Fase 2 (exterior 5 C):  periodo {p2:.0f} s (fórmula {a2[2]:.0f} s), ciclo de trabajo {100*d2:.1f} % (fórmula {100*a2[3]:.1f} %), T entre {mn2:.2f} y {mx2:.2f} C")
log(f"Conmutaciones totales (encendido+apagado): {sw}")
assert abs(p1-a1[2]) < 3 and abs(p2-a2[2]) < 5 and abs(d1-a1[3]) < 0.01 and abs(d2-a2[3]) < 0.01
assert mn1 > S-H-0.05 and mx1 < S+H+0.1

# ---------- 3. Efecto del ancho de banda ----------
log("\n== 3. Efecto de la histéresis H (exterior 10 C, 3 h, sin ruido; H = 0 con 0.15 C de ruido) ==")
rows = []
for Hh in (0.25, 0.5, 1.0, 2.0):
    tt_, TT, uu, sww = simulate(22.0, 3.0, lambda x: 10.0, H=Hh)
    per_h, du, nn, mn, mx = stats(tt_, TT, uu, 1800, 10800)
    ph_an = analytic(10.0, H=Hh)[2]
    rows.append((Hh, per_h, 3600/per_h, mx-mn))
    log(f"H = {Hh}: periodo {per_h:.0f} s (fórmula {ph_an:.0f} s), {3600/per_h:.1f} ciclos/h, oscilación de {mx-mn:.2f} C")
    assert abs(per_h-ph_an) < 4
# H = 0 con ruido
t0_, T0_, u0_, sw0 = simulate(22.0, 1.0, lambda x: 10.0, H=0.0, noise=0.15, seed=3)
t1_, T1_, u1_, sw1 = simulate(22.0, 1.0, lambda x: 10.0, H=1.0, noise=0.15, seed=3)
log(f"Con ruido de medida de 0.15 C durante 1 h: H = 0 -> {sw0} conmutaciones; H = 1 -> {sw1} conmutaciones")
assert sw0 > 100 and sw1 < 20

# ---------- 4. Comparación con la traza del sketch de Wokwi ----------
trace = os.path.join(ROOT, "wokwi", "trace.csv")
if os.path.exists(trace):
    d = np.genfromtxt(trace, delimiter=",", names=True)
    ts, Ts, us = d["t_sim_s"], d["T"], d["heater"].astype(int)
    m1 = (ts >= 1800) & (ts < 5400)
    edges = np.where((us[1:] == 1) & (us[:-1] == 0))[0] + 1
    e1 = edges[(ts[edges] >= 1800) & (ts[edges] < 5400)]
    ps = np.diff(ts[e1]).mean()
    log("\n== 4. Sketch de Arduino (traza del arnés de pruebas, 180 s reales = 3 h simuladas) ==")
    log(f"Periodo del sketch en la fase 1: {ps:.0f} s (fórmula {a1[2]:.0f} s); T entre {Ts[m1].min():.2f} y {Ts[m1].max():.2f} C")
    assert abs(ps-a1[2])/a1[2] < 0.03

open(os.path.join(HERE, "resultados.txt"), "w", encoding="utf-8").write("\n".join(out)+"\n")

# ---------- Gráficas ----------
def style(ax):
    ax.set_facecolor(BG); [s.set_color(GRY) for s in ax.spines.values()]
    ax.tick_params(colors=GRY); ax.xaxis.label.set_color(FG); ax.yaxis.label.set_color(FG)
    ax.title.set_color(FG); ax.grid(color=GRY, alpha=.2)

# 4a. Simulación principal
fig, (ax, ax2) = plt.subplots(2, 1, figsize=(12, 6.75), dpi=160, facecolor=BG, sharex=True, gridspec_kw={"height_ratios": [3, 1]})
style(ax); style(ax2)
ax.plot(t/3600, T, color=GRN, lw=2.5, label="Temperatura T")
ax.axhline(S, color=AMB, ls="--", lw=1.5, label="Consigna 22 °C")
ax.axhline(S+H, color=RED, ls=":", lw=1.8, label="Apagar en 23 °C"); ax.axhline(S-H, color=BLUE, ls=":", lw=1.8, label="Encender en 21 °C")
ax.axvline(1.5, color=GRY, ls=":"); ax.text(1.52, 18.3, "exterior baja de 10 a 5 °C", color=GRY, fontsize=12)
ax.set_ylabel("Temperatura (°C)"); ax.set_title("Termostato On/Off con histéresis (±1 °C)", fontsize=17)
ax.legend(facecolor=BG, edgecolor=GRY, labelcolor=FG, loc="lower right", fontsize=10)
ax2.fill_between(t/3600, 0, u, step="post", color=RED, alpha=.9); ax2.set_yticks([0, 1]); ax2.set_yticklabels(["Apagado", "Encendido"])
ax2.set_xlabel("Tiempo (horas)"); ax2.set_ylabel("Calefactor")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "termostato_histeresis_3h.png"), facecolor=BG); plt.close(fig)

# 4b. Con y sin histéresis, con ruido de medida
fig, axs = plt.subplots(2, 1, figsize=(12, 6.5), dpi=160, facecolor=BG, sharex=True)
for a in axs: style(a)
tm = t0_/60
axs[0].fill_between(tm, 0, u0_, step="post", color=RED); axs[0].set_title(f"Sin histéresis (H = 0) y con ruido del sensor: {sw0} conmutaciones en 1 hora", fontsize=15)
axs[1].fill_between(tm, 0, u1_, step="post", color=GRN); axs[1].set_title(f"Con histéresis (H = 1 °C): {sw1} conmutaciones en 1 hora", fontsize=15)
for a in axs: a.set_yticks([0, 1]); a.set_yticklabels(["Apagado", "Encendido"])
axs[1].set_xlabel("Tiempo (min)")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "con_y_sin_histeresis.png"), facecolor=BG); plt.close(fig)

# 4c. Compromiso: banda vs conmutaciones
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=160, facecolor=BG); style(ax)
Hs = [r[0] for r in rows]; osc = [r[3] for r in rows]; cph = [r[2] for r in rows]
ax.bar([str(x) for x in Hs], cph, color=BLUE, label="Ciclos por hora")
ax.set_xlabel("Media banda H (°C)"); ax.set_ylabel("Ciclos por hora", color=FG)
ax2 = ax.twinx(); ax2.plot([str(x) for x in Hs], osc, color=AMB, lw=3, marker="o", ms=9, label="Oscilación de T (°C)")
ax2.set_ylabel("Oscilación de la temperatura (°C)", color=AMB); ax2.tick_params(colors=GRY)
for s in ax2.spines.values(): s.set_color(GRY)
ax.set_title("Más histéresis: menos conmutaciones, más oscilación", fontsize=16)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "compromiso_banda.png"), facecolor=BG); plt.close(fig)

# 4d. Característica de histéresis del relé (diagrama 01)
fig, ax = plt.subplots(figsize=(12, 6.75), dpi=160, facecolor=BG); style(ax)
ax.plot([17, S+H], [1, 1], color=RED, lw=4); ax.plot([S-H, 27], [0, 0], color=BLUE, lw=4)
ax.plot([S+H, S+H], [1, 0], color=RED, lw=4, ls="--"); ax.plot([S-H, S-H], [0, 1], color=BLUE, lw=4, ls="--")
ax.annotate("", xy=(S+H-0.0, 1.0), xytext=(S+H-1.4, 1.0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=3))
ax.annotate("", xy=(S-H+1.4, 0.0), xytext=(S-H+0.0, 0.0), arrowprops=dict(arrowstyle="->", color=BLUE, lw=0))
ax.annotate("", xy=(S-H, 0.0), xytext=(S-H+1.4, 0.0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=3))
ax.text(S+H+0.15, 0.5, "Sube y pasa de 23 °C:\nse APAGA", color=RED, fontsize=15); ax.text(S-H-0.15, 0.5, "Baja de 21 °C:\nse ENCIENDE", color=BLUE, fontsize=15, ha="right")
ax.axvspan(S-H, S+H, color=AMB, alpha=.15); ax.text(S, 0.5, "Zona de\nhistéresis\n(mantiene\nel estado)", color=AMB, fontsize=14, ha="center", va="center")
ax.set_yticks([0, 1]); ax.set_yticklabels(["Calefactor\napagado", "Calefactor\nencendido"]); ax.set_xlim(17, 27); ax.set_ylim(-0.2, 1.25)
ax.set_xlabel("Temperatura medida (°C)"); ax.set_title("Característica del On/Off con histéresis (consigna 22 °C, H = 1 °C)", fontsize=17)
fig.tight_layout(); fig.savefig(os.path.join(ROOT, "diagrams", "01_curva_histeresis.png"), facecolor=BG); plt.close(fig)
print("graficas ok")
