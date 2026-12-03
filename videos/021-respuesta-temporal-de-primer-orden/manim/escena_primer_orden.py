"""Manim Community: la curva de primer orden, el 63.2 % en t = tau y los múltiplos de tau (Video #21).
NO se pudo renderizar en la máquina del asistente (faltan dependencias del sistema); sigue la API de Manim Community.
Requisitos: Python 3, manim (pip install manim), ffmpeg. No usa LaTeX (solo Text).
Ejecutar:  manim -pqh escena_primer_orden.py PrimerOrden
Errores posibles: ver https://docs.manim.community/en/stable/installation.html si falla pycairo o pango."""
import numpy as np
from manim import *

BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"

class PrimerOrden(Scene):
    def construct(self):
        self.camera.background_color = BG
        tau = 1.0
        ejes = Axes(x_range=[0, 5.6, 1], y_range=[0, 1.1, 0.2], x_length=10, y_length=5,
                    axis_config={"color": GRY, "include_numbers": False, "include_tip": False}).shift(DOWN * 0.3)
        titulo = Text("Respuesta de primer orden", font="Inter", font_size=38, color=FG, weight=BOLD).to_edge(UP)
        etiqueta_y = Text("Salida", font="Inter", font_size=24, color=GRY).next_to(ejes.y_axis, UP)
        etiqueta_x = Text("Tiempo", font="Inter", font_size=24, color=GRY).next_to(ejes.x_axis, RIGHT)
        curva = ejes.plot(lambda t: 1 - np.exp(-t / tau), x_range=[0, 5.5], color=GRN, stroke_width=7)
        final = DashedLine(ejes.c2p(0, 1), ejes.c2p(5.5, 1), color=AMB)
        txt_final = Text("Valor final = K · A", font="Inter", font_size=24, color=AMB).next_to(final, UP, buff=0.1).align_to(final, LEFT)

        self.play(FadeIn(titulo), Create(ejes), FadeIn(etiqueta_y), FadeIn(etiqueta_x))
        self.play(Create(final), FadeIn(txt_final))
        self.play(Create(curva), run_time=3)
        self.wait(0.5)

        # Marcas en tau, 2tau, ... 5tau
        pct = {1: "63.2 %", 2: "86.5 %", 3: "95.0 %", 4: "98.2 %", 5: "99.3 %"}
        for n in range(1, 6):
            yv = 1 - np.exp(-n)
            punto = Dot(ejes.c2p(n * tau, yv), color=AMB, radius=0.1)
            vline = DashedLine(ejes.c2p(n * tau, 0), ejes.c2p(n * tau, yv), color=GRY)
            hline = DashedLine(ejes.c2p(0, yv), ejes.c2p(n * tau, yv), color=GRY)
            marca_x = Text(("" if n == 1 else str(n)) + "τ", font="Inter", font_size=26, color=FG).next_to(ejes.c2p(n * tau, 0), DOWN, buff=0.15)
            marca_y = Text(pct[n], font="Inter", font_size=26, color=AMB).next_to(punto, DOWN + RIGHT, buff=0.12)
            self.play(Create(vline), Create(hline), FadeIn(punto), FadeIn(marca_x), FadeIn(marca_y), run_time=1.0 if n > 1 else 1.6)
            if n == 1:
                self.wait(1.5)

        # Pendiente inicial: la tangente corta el valor final en t = tau
        tangente = DashedLine(ejes.c2p(0, 0), ejes.c2p(1.0, 1.0), color=RED, stroke_width=5)
        txt_t = Text("Pendiente inicial = K · A / τ", font="Inter", font_size=24, color=RED).move_to(ejes.c2p(2.3, 0.3))
        self.play(Create(tangente), FadeIn(txt_t))
        self.wait(3)
