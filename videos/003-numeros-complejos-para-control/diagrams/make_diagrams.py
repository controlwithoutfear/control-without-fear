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
from matplotlib.patches import Arc

def plane(ax, xr, yr, x0=8, x1=58, y0=6, y1=44):
    """Dibuja ejes del plano complejo en coordenadas de la pizarra (0-100 x 0-56.25) y devuelve funciones de mapeo."""
    sx = (x1 - x0) / (xr[1] - xr[0]); sy = (y1 - y0) / (yr[1] - yr[0])
    m = lambda a, b: (x0 + (a - xr[0]) * sx, y0 + (b - yr[0]) * sy)
    ax.add_patch(FancyBboxPatch((x0 - 2, y0 - 2), x1 - x0 + 4, y1 - y0 + 4, boxstyle="round,pad=0.2,rounding_size=1.2", fc=PANEL, ec=GRY, lw=1.5))
    arrow(ax, m(xr[0], 0), m(xr[1], 0), GRY, 2); arrow(ax, m(0, yr[0]), m(0, yr[1]), GRY, 2)
    label(ax, m(xr[1], 0)[0] - 1, m(0, 0)[1] - 2.2, "real", GRY, 13); label(ax, m(0, 0)[0] + 3.5, m(0, yr[1])[1] - 1, "imag", GRY, 13)
    return m, sx, sy

# ---------- 01 El plano complejo: z = 3 + 4j
fig, ax = canvas()
title(ax, "El plano complejo", "Un número complejo es un punto (o una flecha) con dos coordenadas")
m, sx, sy = plane(ax, (-1, 6), (-1, 5.5))
O, Z, A = m(0, 0), m(3, 4), m(3, 0)
arrow(ax, O, Z, BLUE, 4)
ax.plot([A[0], Z[0]], [A[1], Z[1]], color=AMB, lw=3, ls="--"); ax.plot([O[0], A[0]], [O[1], A[1]], color=GRN, lw=3, ls="--")
ax.scatter(*Z, s=140, color=BLUE, zorder=5)
label(ax, Z[0] + 1, Z[1] + 2, "z = 3 + 4j", BLUE, 20, "left", "bold")
label(ax, (O[0] + A[0]) / 2, A[1] - 2.3, "a = 3 (parte real)", GRN, 14); label(ax, A[0] + 1, (A[1] + Z[1]) / 2, "b = 4\n(parte imaginaria)", AMB, 14, "left")
label(ax, (O[0] + Z[0]) / 2 - 7, (O[1] + Z[1]) / 2 + 2, "|z| = 5", BLUE, 17, weight="bold")
ax.add_patch(Arc(O, 9, 9 * sx / sy * 0 + 9, theta1=0, theta2=53.13, color=RED, lw=3)); label(ax, O[0] + 7.5, O[1] + 2.8, "θ = 53.13°", RED, 14, "left")
box(ax, 66, 26, 31, 14, "j² = −1\nz = a + jb", AMB, fs=20)
box(ax, 66, 8, 31, 14, "|z| = √(a² + b²) = √25 = 5\nθ = atan2(b, a)", BLUE, fs=14)
save(fig, "01_plano_complejo")

# ---------- 02 Rectangular vs polar
fig, ax = canvas()
title(ax, "Dos formas de escribir lo mismo", "Rectangular para sumar y restar, polar para multiplicar y dividir")
box(ax, 5, 12, 40, 28, "", BLUE)
label(ax, 25, 36, "Rectangular", BLUE, 24, weight="bold"); label(ax, 25, 29, "z = a + jb", FG, 24, weight="bold")
label(ax, 25, 21, "a = parte real\nb = parte imaginaria", GRY, 16)
box(ax, 55, 12, 40, 28, "", AMB)
label(ax, 75, 36, "Polar", AMB, 24, weight="bold"); label(ax, 75, 29, "z = r ∠ θ", FG, 24, weight="bold")
label(ax, 75, 21, "r = módulo (largo)\nθ = ángulo (hacia dónde apunta)", GRY, 16)
arrow(ax, (45.8, 29), (54.2, 29), AMB, 3); arrow(ax, (54.2, 24), (45.8, 24), BLUE, 3)
label(ax, 50, 32.5, "r = √(a²+b²)", AMB, 13); label(ax, 50, 20.5, "a = r·cos θ\nb = r·sen θ", BLUE, 13)
box(ax, 14, 1.5, 72, 7.5, "3 + 4j  =  5 ∠ 53.13°        2 ∠ 30°  =  1.7321 + 1j", GRN, fs=19)
save(fig, "02_rectangular_vs_polar")

# ---------- 03 Producto en polar
fig, ax = canvas()
title(ax, "Multiplicar en polar", "Módulos se multiplican, ángulos se suman:  z1 = 3 + 4j,  z2 = 1 − 1j,  z1·z2 = 7 + 1j")
m, sx, sy = plane(ax, (-1, 8), (-2.2, 5.5), 4, 52, 5, 44)
O = m(0, 0)
for z, c, nm in ((3 + 4j, BLUE, "z1  5∠53.13°"), (1 - 1j, AMB, "z2  1.414∠−45°"), (7 + 1j, GRN, "z1·z2  7.071∠8.13°")):
    P = m(z.real, z.imag); arrow(ax, O, P, c, 4); ax.scatter(*P, s=100, color=c, zorder=5)
    if z.real > 5: label(ax, P[0] + 1, P[1] + 2.4, nm, c, 14, "right", "bold")
    else: label(ax, P[0] + 1, P[1] + (2.2 if z.imag > 0 else -2.4), nm, c, 14, "left", "bold")
box(ax, 60, 24, 36, 18, "5 × 1.414 = 7.071\n53.13° + (−45°) = 8.13°", GRN, fs=18)
box(ax, 60, 7, 36, 13, "Dividir: módulos se dividen,\nángulos se restan", AMB, fs=16)
save(fig, "03_producto_en_polar")
