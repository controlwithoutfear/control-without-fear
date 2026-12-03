"""Manim Community: animación del lazo abierto que se convierte en lazo cerrado (Video #1).
NO se pudo renderizar en la máquina del asistente (faltan dependencias del sistema); el código sigue la API de Manim Community.
Requisitos: Python 3, manim (pip install manim), ffmpeg. No usa LaTeX (solo Text).
Ejecutar:  manim -pqh escena_lazo_cerrado.py LazoAbiertoACerrado
Errores posibles: si falla la instalación de pycairo/pango, ver https://docs.manim.community/en/stable/installation.html"""
from manim import *

BG, FG, BLUE, AMB, GRN, RED, GRY = "#0B1F3A", "#F8FAFC", "#2F80ED", "#F5A623", "#2EB67D", "#E5484D", "#94A3B8"

def bloque(texto, color=BLUE, w=2.4, h=1.1):
    caja = RoundedRectangle(corner_radius=0.15, width=w, height=h, color=color, stroke_width=5, fill_color="#10294B", fill_opacity=1)
    return VGroup(caja, Text(texto, font="Inter", font_size=26, color=FG, weight=BOLD))

class LazoAbiertoACerrado(Scene):
    def construct(self):
        self.camera.background_color = BG
        titulo = Text("Lazo abierto", font="Inter", font_size=44, color=FG, weight=BOLD).to_edge(UP)
        ctrl, act, planta = bloque("Controlador"), bloque("Actuador"), bloque("Planta")
        fila = VGroup(ctrl, act, planta).arrange(RIGHT, buff=0.9).shift(UP * 0.4)
        ref = Text("r", font="Inter", font_size=32, color=AMB).next_to(ctrl, LEFT, buff=1.4)
        sal = Text("y", font="Inter", font_size=32, color=GRN).next_to(planta, RIGHT, buff=1.4)
        flechas = VGroup(
            Arrow(ref.get_right(), ctrl.get_left(), color=AMB, buff=0.1),
            Arrow(ctrl.get_right(), act.get_left(), color=FG, buff=0.1),
            Arrow(act.get_right(), planta.get_left(), color=FG, buff=0.1),
            Arrow(planta.get_right(), sal.get_left(), color=GRN, buff=0.1),
        )
        pert = bloque("Perturbación d", RED, w=2.8, h=0.9).next_to(planta, UP, buff=0.9)
        flecha_d = Arrow(pert.get_bottom(), planta.get_top(), color=RED, buff=0.1)

        self.play(FadeIn(titulo))
        self.play(FadeIn(ref), Create(flechas[0]), FadeIn(ctrl))
        self.play(Create(flechas[1]), FadeIn(act))
        self.play(Create(flechas[2]), FadeIn(planta))
        self.play(Create(flechas[3]), FadeIn(sal))
        self.wait(1)
        self.play(FadeIn(pert), Create(flecha_d))
        nota = Text("Si algo cambia, nadie se entera", font="Inter", font_size=30, color=RED).to_edge(DOWN)
        self.play(FadeIn(nota)); self.wait(2)

        # Cerrar el lazo: sensor + comparador
        self.play(FadeOut(nota), Transform(titulo, Text("Lazo cerrado", font="Inter", font_size=44, color=FG, weight=BOLD).to_edge(UP)))
        comp = Circle(radius=0.3, color=AMB, stroke_width=5, fill_color="#10294B", fill_opacity=1).move_to(ctrl.get_left() + LEFT * 0.9)
        mas = Text("+", font="Inter", font_size=26, color=FG).next_to(comp, UL, buff=0.02)
        menos = Text("−", font="Inter", font_size=30, color=FG).next_to(comp, DOWN, buff=0.05)
        sensor = bloque("Sensor", GRN, w=2.2, h=0.9).move_to(DOWN * 2)
        punto = sal.get_left() + LEFT * 0.4
        ruta = VMobject(color=GRN, stroke_width=6).set_points_as_corners(
            [planta.get_right() + RIGHT * 0.5, [planta.get_right()[0] + 0.5, sensor.get_center()[1], 0], sensor.get_right()])
        ruta2 = Arrow(sensor.get_left(), [comp.get_center()[0], sensor.get_center()[1], 0], color=GRN, buff=0)
        ruta3 = Arrow([comp.get_center()[0], sensor.get_center()[1], 0], comp.get_bottom(), color=GRN, buff=0.05)
        self.play(FadeOut(flechas[0]), FadeIn(comp), FadeIn(mas), FadeIn(menos))
        self.play(Create(Arrow(ref.get_right(), comp.get_left(), color=AMB, buff=0.1)),
                  Create(Arrow(comp.get_right(), ctrl.get_left(), color=FG, buff=0.1)))
        self.play(Create(ruta), FadeIn(sensor), Create(ruta2), Create(ruta3))
        err = Text("e = r − y", font="Inter", font_size=32, color=AMB).next_to(comp, UP, buff=0.9)
        self.play(FadeIn(err))
        self.wait(3)
