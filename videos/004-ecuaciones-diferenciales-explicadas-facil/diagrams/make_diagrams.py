"""Diagramas de Control Without Fear (PNG + SVG), identidad visual del canal.
Requisitos: numpy, matplotlib.  Ejecutar desde esta carpeta:  python make_diagrams.py
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
BG, PANEL, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#10294B", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"
plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = ["DejaVu Sans"]

def canvas(w=12.8, h=7.2):
    fig = plt.figure(figsize=(w, h), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 56.25 if abs(w/h-16/9) < .01 else 100*h/w)
    ax.axis("off"); return fig, ax

def box(ax, x, y, w, h, text="", color=BLUE, tc=FG, fs=17, fill=PANEL, lw=2.5, weight="bold"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.2", fc=fill, ec=color, lw=lw))
    if text: ax.text(x + w/2, y + h/2, text, ha="center", va="center", color=tc, fontsize=fs, fontweight=weight, linespacing=1.35)

def arrow(ax, p, q, color=GRY, lw=3, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=22, color=color, lw=lw, connectionstyle=f"arc3,rad={rad}"))

def label(ax, x, y, text, color=FG, fs=17, ha="center", weight="normal", va="center"):
    ax.text(x, y, text, ha=ha, va=va, color=color, fontsize=fs, fontweight=weight, linespacing=1.4)

def title(ax, text, sub=None):
    ax.text(50, 52, text, ha="center", va="center", color=FG, fontsize=26, fontweight="bold")
    if sub: ax.text(50, 47.6, sub, ha="center", va="center", color=GRY, fontsize=15)

def save(fig, name):
    fig.savefig(os.path.join(HERE, name + ".png"), facecolor=BG)
    fig.savefig(os.path.join(HERE, name + ".svg"), facecolor=BG)
    plt.close(fig); print("ok", name)

# ---------- 01 Derivada = pendiente = tasa de cambio
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor=BG)
ax = fig.add_axes([0.07, 0.12, 0.52, 0.68], facecolor=PANEL)
for s_ in ax.spines.values(): s_.set_color(GRY)
ax.tick_params(colors=GRY); ax.grid(color=GRY, alpha=.2)
t = np.linspace(0, 3600, 400); T = 20 + 70 * np.exp(-t / 600)
ax.plot(t / 60, T, color=BLUE, lw=4)
t0 = 600; T_0 = 20 + 70 * np.exp(-t0 / 600); sl = -70 / 600 * np.exp(-t0 / 600)
tt = np.linspace(200, 1100, 10); ax.plot(tt / 60, T_0 + sl * (tt - t0), color=AMB, lw=3, ls="--")
ax.scatter([t0 / 60], [T_0], s=120, color=AMB, zorder=5)
ax.set_xlabel("Tiempo (min)", color=FG, fontsize=14); ax.set_ylabel("Temperatura (°C)", color=FG, fontsize=14)
ax.text(11.2, 53, "pendiente en t = 10 min:\n−0.0429 °C/s = −2.6 °C/min", color=AMB, fontsize=13)
ax.text(22, 72, "La derivada dT/dt es la pendiente\nde la curva en cada instante", color=FG, fontsize=13)
fig.text(0.5, 0.92, "La derivada es la rapidez de cambio", ha="center", color=FG, fontsize=26, fontweight="bold")
fig.text(0.5, 0.865, "Como el velocímetro: no dice dónde estás, dice qué tan rápido cambias", ha="center", color=GRY, fontsize=15)
box_ax = fig.add_axes([0.62, 0.12, 0.36, 0.68]); box_ax.set_xlim(0, 36); box_ax.set_ylim(0, 68); box_ax.axis("off")
for i, (a, b, col) in enumerate([("d/dt  t²  =  2t", "en t = 3 → 6", BLUE), ("d/dt  e^(a·t)  =  a·e^(a·t)", "e^(2t) en t = 0.5 → 5.4366", AMB), ("d/dt  sen t  =  cos t", "en t = 0 → 1", GRN)]):
    y0 = 46 - i * 22
    box_ax.add_patch(FancyBboxPatch((0.5, y0), 35, 17, boxstyle="round,pad=0.2,rounding_size=1.2", fc=PANEL, ec=col, lw=2.5))
    box_ax.text(18, y0 + 11, a, ha="center", va="center", color=FG, fontsize=16, fontweight="bold"); box_ax.text(18, y0 + 4.5, b, ha="center", va="center", color=GRY, fontsize=12)
save(fig, "01_derivada_pendiente")

# ---------- 02 De ecuación diferencial a ecuación algebraica
fig, ax = canvas()
title(ax, "El truco: probar e^(s·t)", "Una ecuación diferencial se convierte en una ecuación de álgebra que ya sabes resolver")
pasos = [("Ecuación\ndiferencial", "τ·dy/dt + y = 0", BLUE), ("Probar\ny = e^(s·t)", "τ·s·e^(st) + e^(st) = 0", AMB),
         ("Dividir entre\ne^(st)", "τ·s + 1 = 0", AMB), ("Raíz\n(video #2)", "s = −1/τ", GRN), ("Solución", "y = e^(−t/τ)", GRN)]
for i, (a, b, col) in enumerate(pasos):
    x = 3 + i * 19.4
    box(ax, x, 24, 16, 14, a, col, fs=14); label(ax, x + 8, 19, b, FG, 13, weight="bold")
    if i < 4: arrow(ax, (x + 16.6, 31), (x + 18.8, 31), GRY)
box(ax, 12, 3, 76, 10, "Con 2.º orden: m·s² + c·s + k = 0  →  raíces −0.25 ± 1.98j (videos #2 y #3)", RED, fs=16)
save(fig, "02_de_edo_a_algebra")

# ---------- 03 Vocabulario: orden, lineal, homogénea
fig, ax = canvas()
title(ax, "Vocabulario de las ecuaciones diferenciales", "Cinco palabras que vas a escuchar siempre")
filas = [("Orden", "la derivada más alta que aparece", "τ·y' + y = K·u  → 1.er orden ;  m·x'' + c·x' + k·x = F  → 2.º orden", BLUE),
         ("Lineal", "y y sus derivadas solo multiplicadas por números y sumadas", "τ·y' + y = K·u  es lineal ;  A·h' = q − k·√h  NO lo es", GRN),
         ("Coef. constantes", "los números (τ, K, m, c, k) no cambian con el tiempo", "es el caso de casi todo este canal", AMB),
         ("Homogénea / forzada", "sin entrada (= 0) o con entrada u(t) o F", "τ·y' + y = 0  vs  τ·y' + y = K·u", AMB),
         ("Condiciones iniciales", "valores de partida; un 1.er orden necesita 1, uno de 2.º orden necesita 2", "T(0) = 90 °C ;  x(0) = 0 y x'(0) = 0", RED)]
for i, (a, b, c, col) in enumerate(filas):
    y0 = 36.5 - i * 8.2
    box(ax, 3, y0, 20, 6.4, a, col, fs=14); label(ax, 25, y0 + 4.4, b, FG, 14, "left", "bold"); label(ax, 25, y0 + 1.6, c, GRY, 12, "left")
save(fig, "03_vocabulario")
