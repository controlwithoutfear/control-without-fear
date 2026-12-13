"""Manim Community: la derivada de la temperatura de la taza es la pendiente de la curva (Video #4).
T(t) = 20 + 70 e^(-t/600) (en minutos: t/10). Una recta tangente recorre la curva y muestra dT/dt en cada instante.
Requisitos: Python 3, manim (pip install manim), ffmpeg. No usa LaTeX (solo Text).
Ejecutar:  manim -pqh escena_derivada_taza.py DerivadaTaza
Probada: se renderizó el último cuadro con Manim Community 0.22.1 (manim -ql -s escena_derivada_taza.py DerivadaTaza); la animación completa no se exportó a video.
"""
import numpy as np
from manim import *

BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"
TAU_MIN = 10.0                                   # 600 s = 10 min
T = lambda tm: 20 + 70 * np.exp(-tm / TAU_MIN)          # tm en minutos
dT = lambda tm: -7 * np.exp(-tm / TAU_MIN)              # °C por minuto  (= -(T-20)/10)

class DerivadaTaza(Scene):
    def construct(self):
        self.camera.background_color = BG
        ejes = Axes(x_range=[0, 60, 10], y_range=[0, 100, 20], x_length=9, y_length=5,
                    axis_config={"color": GRY, "include_numbers": False, "include_tip": False}).shift(DOWN * 0.3)
        titulo = Text("La derivada es la pendiente", font="Inter", font_size=38, color=FG, weight=BOLD).to_edge(UP)
        curva = ejes.plot(T, x_range=[0, 60], color=BLUE, stroke_width=6)
        tm = ValueTracker(0.0)
        punto = always_redraw(lambda: Dot(ejes.c2p(tm.get_value(), T(tm.get_value())), color=AMB, radius=0.12))
        tangente = always_redraw(lambda: Line(
            ejes.c2p(tm.get_value() - 4, T(tm.get_value()) - 4 * dT(tm.get_value())),
            ejes.c2p(tm.get_value() + 8, T(tm.get_value()) + 8 * dT(tm.get_value())), color=AMB, stroke_width=5))
        texto = always_redraw(lambda: Text(f"t = {tm.get_value():4.1f} min     dT/dt = {dT(tm.get_value()):5.2f} °C/min",
                                           font="Inter", font_size=28, color=AMB).to_edge(DOWN))
        self.play(FadeIn(titulo), Create(ejes))
        self.play(Create(curva), run_time=2)
        self.add(punto, tangente, texto)
        self.play(tm.animate.set_value(10.0), run_time=4, rate_func=smooth)   # en 10 min la pendiente vale -2.58 °C/min
        self.wait(1)
        self.play(tm.animate.set_value(40.0), run_time=4, rate_func=smooth)   # la curva se aplana
        self.wait(1)
