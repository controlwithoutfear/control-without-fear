"""Manim Community: el termostato con histéresis (Video #43): la temperatura sube y baja entre dos umbrales y el relé conmuta.
NO se pudo renderizar en la máquina del asistente (faltan dependencias del sistema); sigue la API de Manim Community.
Requisitos: Python 3, manim (pip install manim), ffmpeg. No usa LaTeX (solo Text).
Ejecutar:  manim -pqh escena_histeresis.py Histeresis
Errores posibles: ver https://docs.manim.community/en/stable/installation.html si falla pycairo o pango."""
import numpy as np
from manim import *

BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"

def trayectoria(horas=1.3, dt=10.0, tau=1200.0, K=20.0, S=22.0, H=1.0, Text=10.0, T0=18.0):
    """Cuarto de primer orden con termostato On/Off con histéresis (mismos parámetros que el proyecto)."""
    ts, Ts, us = [], [], []
    T, u = T0, 0
    for k in range(int(horas * 3600 / dt) + 1):
        if T < S - H: u = 1
        elif T > S + H: u = 0
        ts.append(k * dt / 3600); Ts.append(T); us.append(u)
        Teq = Text + K * u
        T = Teq + (T - Teq) * np.exp(-dt / tau)
    return np.array(ts), np.array(Ts), np.array(us)

class Histeresis(Scene):
    def construct(self):
        self.camera.background_color = BG
        t, T, u = trayectoria()
        ejes = Axes(x_range=[0, 1.3, 0.25], y_range=[17, 24, 1], x_length=10.5, y_length=4.8,
                    axis_config={"color": GRY, "include_numbers": False, "include_tip": False}).shift(DOWN * 0.2 + LEFT * 0.4)
        titulo = Text("Termostato On/Off con histéresis", font="Inter", font_size=36, color=FG, weight=BOLD).to_edge(UP)
        alto = DashedLine(ejes.c2p(0, 23), ejes.c2p(1.3, 23), color=RED)
        bajo = DashedLine(ejes.c2p(0, 21), ejes.c2p(1.3, 21), color=BLUE)
        et_alto = Text("Apagar: 23 °C", font="Inter", font_size=22, color=RED).next_to(alto, UP, buff=0.05).align_to(alto, RIGHT)
        et_bajo = Text("Encender: 21 °C", font="Inter", font_size=22, color=BLUE).next_to(bajo, DOWN, buff=0.05).align_to(bajo, RIGHT)
        banda = Rectangle(width=ejes.c2p(1.3, 0)[0] - ejes.c2p(0, 0)[0], height=ejes.c2p(0, 23)[1] - ejes.c2p(0, 21)[1],
                          fill_color=AMB, fill_opacity=0.12, stroke_width=0).move_to((ejes.c2p(0.65, 22)))
        self.play(FadeIn(titulo), Create(ejes))
        self.play(Create(alto), Create(bajo), FadeIn(et_alto), FadeIn(et_bajo), FadeIn(banda))

        # Indicador del calefactor
        luz = Circle(radius=0.35, fill_opacity=1, stroke_width=4, color=RED, fill_color=RED).to_corner(UR).shift(DOWN * 0.8)
        etiqueta = Text("Calefactor", font="Inter", font_size=24, color=FG).next_to(luz, DOWN)
        self.play(FadeIn(luz), FadeIn(etiqueta))

        # Trazar la curva por tramos, cambiando el color del indicador en cada conmutación
        inicio = 0
        for i in range(1, len(t)):
            if u[i] != u[i - 1] or i == len(t) - 1:
                tramo = ejes.plot_line_graph(t[inicio:i + 1], T[inicio:i + 1], add_vertex_dots=False,
                                             line_color=GRN, stroke_width=5)
                encendido = bool(u[inicio])
                color = RED if encendido else GRY
                self.play(Create(tramo), luz.animate.set_fill(color).set_stroke(color),
                          run_time=max(0.35, (i - inicio) * 0.01))
                inicio = i
        nota = Text("Entre 21 y 23 °C mantiene su estado", font="Inter", font_size=28, color=AMB).to_edge(DOWN)
        self.play(FadeIn(nota)); self.wait(3)
