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

# ---------- 01 Despejar paso a paso
fig, ax = canvas()
title(ax, "Despejar: dejar la incógnita sola", "Mismos números del video #1: K = 0.8, Kp = 10, r = 1")
pasos = [("1", "y = Kp·K·(r − y)", "lo que sabemos del lazo cerrado", BLUE),
         ("2", "y = Kp·K·r − Kp·K·y", "repartir (multiplicar por cada término)", BLUE),
         ("3", "y + Kp·K·y = Kp·K·r", "pasar la y al otro lado (cambia de signo)", AMB),
         ("4", "y·(1 + Kp·K) = Kp·K·r", "factor común: sacar la y", AMB),
         ("5", "y = Kp·K·r / (1 + Kp·K)", "dividir entre lo que acompaña a y", GRN)]
for i, (n, eq, why, col) in enumerate(pasos):
    yy = 39 - i * 7.0
    box(ax, 6, yy - 2.6, 5, 5.2, n, col, fs=20, fill=BG)
    label(ax, 14, yy, eq, FG, 24, "left", "bold"); label(ax, 62, yy, why, GRY, 16, "left")
box(ax, 14, 0.6, 72, 5.0, "8 / 9 = 0.8889  →  el 0.889 del video #1", GRN, fs=22)
save(fig, "01_despejar")

# ---------- 02 Raíces, factores y coeficientes
fig, ax = canvas()
title(ax, "Tres caras del mismo polinomio", "Raíces ⇄ factores ⇄ coeficientes")
box(ax, 4, 22, 28, 17, "Raíces\ns = −1\ns = −2", GRN, fs=22)
box(ax, 36, 22, 28, 17, "Factores\n(s + 1)·(s + 2)", AMB, fs=22)
box(ax, 68, 22, 28, 17, "Coeficientes\ns² + 3s + 2", BLUE, fs=22)
arrow(ax, (32.6, 33), (35.4, 33), AMB); arrow(ax, (64.6, 33), (67.4, 33), BLUE)
arrow(ax, (67.4, 27), (64.6, 27), AMB); arrow(ax, (35.4, 27), (32.6, 27), GRN)
label(ax, 34, 42, "cada raíz r da un factor (s − r)", GRY, 14); label(ax, 66, 42, "multiplicar los factores", GRY, 14)
label(ax, 66, 18.5, "raíces con la cuadrática o con roots()", GRY, 14); label(ax, 34, 18.5, "s = −1 → (s − (−1)) = (s + 1)", GRY, 14)
box(ax, 14, 3, 72, 10, "Atajo (Vieta):  suma de raíces = −b/a = −3     producto = c/a = 2", RED, fs=19)
save(fig, "02_raices_factores_coeficientes")

# ---------- 03 Tres casos del discriminante
fig, ax = canvas()
title(ax, "Cuadrática a·s² + b·s + c = 0", "s = (−b ± √D) / (2a),   D = b² − 4ac")
casos = [("D > 0", "dos raíces reales", "s² + 3s + 2\nD = 1\ns = −1  y  s = −2", GRN),
         ("D = 0", "una raíz doble", "s² + 2s + 1\nD = 0\ns = −1  (doble)", AMB),
         ("D < 0", "dos raíces complejas", "s² + 2s + 5\nD = −16\ns = −1 ± 2j", RED)]
for i, (a, b, c, col) in enumerate(casos):
    x = 4 + i * 32.5
    box(ax, x, 6, 29, 36, "", col)
    label(ax, x + 14.5, 37.5, a, col, 30, weight="bold"); label(ax, x + 14.5, 31.5, b, FG, 17)
    label(ax, x + 14.5, 17, c, FG, 20, weight="bold")
save(fig, "03_tres_casos_discriminante")
