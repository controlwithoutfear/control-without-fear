"""Manim Community: las dos raíces de s^2 + 2s + K se mueven al subir K de 0 a 10 (Video #2).
Requisitos: Python 3, manim (pip install manim), ffmpeg. No usa LaTeX (solo Text).
Ejecutar:  manim -pqh escena_mapa_de_raices.py MapaDeRaices
Probada: se renderizó el último cuadro con Manim Community 0.22.1 (manim -ql -s escena_mapa_de_raices.py MapaDeRaices); la animación completa no se exportó a video.
"""
import numpy as np
from manim import *

BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"

def raices(K):
    """Raíces de s^2 + 2s + K como pares (real, imaginaria)."""
    D = 4 - 4 * K
    if D >= 0:
        return (-1 + np.sqrt(D) / 2, 0.0), (-1 - np.sqrt(D) / 2, 0.0)
    w = np.sqrt(-D) / 2
    return (-1.0, w), (-1.0, -w)

class MapaDeRaices(Scene):
    def construct(self):
        self.camera.background_color = BG
        titulo = Text("Raíces de s² + 2s + K", font="Inter", font_size=38, color=FG, weight=BOLD).to_edge(UP)
        ejes = Axes(x_range=[-2.5, 0.5, 0.5], y_range=[-3.5, 3.5, 1], x_length=9, y_length=5,
                    axis_config={"color": GRY, "include_numbers": False, "include_tip": False}).shift(DOWN * 0.4)
        et_x = Text("parte real", font="Inter", font_size=22, color=GRY).next_to(ejes.x_axis, DOWN, buff=0.15).align_to(ejes.x_axis, RIGHT)
        et_y = Text("parte imaginaria", font="Inter", font_size=22, color=GRY).next_to(ejes.y_axis, UP, buff=0.1)
        K = ValueTracker(0.0)
        def punto(i):
            return always_redraw(lambda: Dot(ejes.c2p(*raices(K.get_value())[i]), radius=0.14, color=AMB))
        p1, p2 = punto(0), punto(1)
        etiqueta = always_redraw(lambda: Text(f"K = {K.get_value():4.1f}   D = {4 - 4 * K.get_value():5.1f}", font="Inter",
                                              font_size=30, color=FG).to_edge(DOWN))
        self.play(FadeIn(titulo), Create(ejes), FadeIn(et_x), FadeIn(et_y))
        self.add(p1, p2, etiqueta)
        self.play(K.animate.set_value(1.0), run_time=3, rate_func=linear)   # se juntan en -1
        self.wait(0.5)
        self.play(K.animate.set_value(10.0), run_time=5, rate_func=linear)  # se separan en vertical
        self.wait(1)
