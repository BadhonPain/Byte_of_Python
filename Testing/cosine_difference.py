from manim import *

class TestCircle(Scene):
    def construct(self):
        circle = Circle(radius=2, color=BLUE)   # Circle আঁকা
        self.play(Create(circle))

        dot = Dot(point=circle.point_at_angle(45 * DEGREES), color=RED)  # লাল dot
        self.play(FadeIn(dot))

        text = Text("Hello Badhon!", font_size=36)   # টেক্সট লেখা
        text.to_edge(DOWN)
        self.play(Write(text))

        self.wait(2)
