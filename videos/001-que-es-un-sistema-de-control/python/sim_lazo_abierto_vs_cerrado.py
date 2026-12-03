"""Validación en Python (python-control) de la comparación lazo abierto vs lazo cerrado.
Objetivo: comprobar los números que se muestran en el video y en el script de MATLAB.
Requisitos: numpy, matplotlib, control.  Ejecutar (desde esta carpeta): python sim_lazo_abierto_vs_cerrado.py
Modelo: planta de primer orden  G(s) = K/(tau*s+1); perturbación d sumada a la entrada de la planta.
"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import control as ct
from pathlib import Path

OUT = Path(__file__).resolve().parent  # write plots next to this script

# Parámetros (los mismos del script de MATLAB y de Simulink)
K_nom, K_real, tau = 1.0, 0.8, 10.0   # el diseño supone K=1; la planta real tiene K=0.8
r, d_val, t_d, Kp = 1.0, -0.2, 60.0, 10.0
t = np.linspace(0, 120, 6001)
d = np.where(t >= t_d, d_val, 0.0)
ru = np.full_like(t, r)

G = ct.tf([K_real], [tau, 1])
# Lazo abierto: u = r / K_nom (calibrado con el modelo nominal), sin sensor
u_ol = ru / K_nom
_, y_ol = ct.forced_response(G, t, u_ol + d)
# Lazo cerrado con controlador proporcional u = Kp (r - y)
T_r = ct.feedback(Kp * G, 1)        # r -> y
T_d = ct.feedback(G, Kp)            # d -> y
_, y_r = ct.forced_response(T_r, t, ru)
_, y_d = ct.forced_response(T_d, t, d)
y_cl = y_r + y_d
# señal de control en lazo cerrado: u = Kp (r - y)
u_cl = Kp * (ru - y_cl)

def val(y, tt): return float(y[np.searchsorted(t, tt)])
res = {
 "y_ol_antes_perturbacion (t=59 s)": val(y_ol, 59),
 "y_ol_despues_perturbacion (t=119 s)": val(y_ol, 119),
 "y_cl_antes_perturbacion (t=59 s)": val(y_cl, 59),
 "y_cl_despues_perturbacion (t=119 s)": val(y_cl, 119),
 "error_ol_antes_%": 100*(r-val(y_ol,59)),
 "error_ol_despues_%": 100*(r-val(y_ol,119)),
 "error_cl_antes_%": 100*(r-val(y_cl,59)),
 "error_cl_despues_%": 100*(r-val(y_cl,119)),
 "tau_cl_s": tau/(1+Kp*K_real),
}
# Verificación analítica
ss_ol = K_real*(r/K_nom); ss_ol_d = K_real*(r/K_nom + d_val)
ss_cl = Kp*K_real*r/(1+Kp*K_real); ss_cl_d = (Kp*K_real*r + K_real*d_val)/(1+Kp*K_real)
assert abs(res["y_ol_antes_perturbacion (t=59 s)"]-ss_ol) < 5e-3
assert abs(res["y_ol_despues_perturbacion (t=119 s)"]-ss_ol_d) < 5e-3
assert abs(res["y_cl_antes_perturbacion (t=59 s)"]-ss_cl) < 5e-3
assert abs(res["y_cl_despues_perturbacion (t=119 s)"]-ss_cl_d) < 5e-3
with open(OUT / "resultados.txt", "w", encoding="utf-8") as f:
    for k,v in res.items(): f.write(f"{k}: {v:.4f}\n")
    f.write(f"analitico ol: {ss_ol:.4f} -> {ss_ol_d:.4f}; cl: {ss_cl:.4f} -> {ss_cl_d:.4f}\n")
print((OUT / "resultados.txt").read_text(encoding="utf-8"))

# Gráficas con la identidad visual del canal
BG,FG,BLUE,AMB,GRN,RED,GRY = "#0B1F3A","#F8FAFC","#2F80ED","#F5A623","#2EB67D","#E5484D","#94A3B8"
def style(ax):
    ax.set_facecolor(BG); [s.set_color(GRY) for s in ax.spines.values()]
    ax.tick_params(colors=GRY); ax.xaxis.label.set_color(FG); ax.yaxis.label.set_color(FG)
    ax.title.set_color(FG); ax.grid(color=GRY, alpha=.2)
fig, ax = plt.subplots(figsize=(10,5.6), dpi=160, facecolor=BG); style(ax)
ax.axhline(r, color=AMB, ls="--", lw=2, label="Referencia r = 1")
ax.plot(t, y_ol, color=RED, lw=3, label="Lazo abierto")
ax.plot(t, y_cl, color=GRN, lw=3, label="Lazo cerrado (Kp = 10)")
ax.axvline(t_d, color=GRY, ls=":"); ax.text(t_d+1, 0.05, "perturbación (agua fría)", color=GRY)
ax.set_xlabel("Tiempo (s)"); ax.set_ylabel("Salida y(t)"); ax.set_ylim(0, 1.1)
ax.set_title("Lazo abierto vs lazo cerrado: misma planta, misma perturbación")
ax.legend(facecolor=BG, edgecolor=GRY, labelcolor=FG, loc="lower right")
fig.tight_layout(); fig.savefig(OUT / "comparacion_lazo_abierto_cerrado.png", facecolor=BG); plt.close(fig)

fig, ax = plt.subplots(figsize=(10,4), dpi=160, facecolor=BG); style(ax)
ax.plot(t, u_ol, color=RED, lw=3, label="u en lazo abierto (fija)")
ax.plot(t, u_cl, color=GRN, lw=3, label="u en lazo cerrado")
ax.set_xlim(0, 30); ax.set_xlabel("Tiempo (s)"); ax.set_ylabel("Señal de control u(t)")
ax.set_title("El controlador reacciona al error; en lazo abierto u nunca cambia")
ax.legend(facecolor=BG, edgecolor=GRY, labelcolor=FG)
fig.tight_layout(); fig.savefig(OUT / "senal_de_control.png", facecolor=BG); plt.close(fig)
