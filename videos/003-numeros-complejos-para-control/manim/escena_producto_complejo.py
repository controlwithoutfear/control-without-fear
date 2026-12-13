"""Manim Community: multiplicar por z2 = 1 - j estira y gira la flecha de z1 = 3 + 4j (Video #3).
Requisitos: Python 3, manim (pip install manim), ffmpeg. No usa LaTeX (solo Text).
Ejecutar:  manim -pqh escena_producto_complejo.py ProductoComplejo
Probada: se renderizó el último cuadro con Manim Community 0.22.1 (manim -ql -s escena_producto_complejo.py ProductoComplejo); la animación completa no se exportó a video.
"""
import numpy as np
from manim import *

BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"

class ProductoComplejo(Scene):
    def construct(self):
        self.camera.background_color = BG
        z1, z2 = 3 + 4j, 1 - 1j
        zp = z1 * z2                                   # 7 + 1j
        ejes = Axes(x_range=[-1, 8, 1], y_range=[-2, 5, 1], x_length=9, y_length=6,
                    axis_config={"color": GRY, "include_numbers": False, "include_tip": False}).shift(LEFT * 1.5 + DOWN * 0.3)
        P = lambda z: ejes.c2p(z.real, z.imag)
        titulo = Text("Multiplicar = estirar y girar", font="Inter", font_size=36, color=FG, weight=BOLD).to_edge(UP)
        f1 = Arrow(P(0j), P(z1), buff=0, color=BLUE, stroke_width=6)
        t1 = Text("z1 = 3 + 4j   (5 ∠ 53.13°)", font="Inter", font_size=24, color=BLUE).next_to(P(z1), UP, buff=0.15)
        f2 = Arrow(P(0j), P(z2), buff=0, color=AMB, stroke_width=6)
        t2 = Text("z2 = 1 − j   (1.414 ∠ −45°)", font="Inter", font_size=24, color=AMB).next_to(P(z2), DOWN, buff=0.15)
        fp = Arrow(P(0j), P(zp), buff=0, color=GRN, stroke_width=6)
        tp = Text("z1·z2 = 7 + j   (7.071 ∠ 8.13°)", font="Inter", font_size=24, color=GRN).next_to(P(zp), UP, buff=0.15).shift(LEFT * 1.0)
        regla = Text("módulos: 5 × 1.414 = 7.071\nángulos: 53.13° + (−45°) = 8.13°", font="Inter", font_size=26, color=FG).to_corner(DR).shift(UP * 0.5)
        self.play(FadeIn(titulo), Create(ejes))
        self.play(GrowArrow(f1), FadeIn(t1))
        self.play(GrowArrow(f2), FadeIn(t2))
        self.wait(0.5)
        # la flecha de z1 gira -45 grados y se estira por 1.414 hasta convertirse en z1*z2
        copia = f1.copy()
        self.play(Transform(copia, fp), run_time=2.5)
        self.play(FadeIn(tp), FadeIn(regla))
        self.wait(2)
