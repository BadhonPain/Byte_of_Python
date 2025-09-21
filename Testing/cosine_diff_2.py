from manim import *

class DynamicFibonacciSpiral(Scene):
    def construct(self):
        fib_numbers = [1, 1, 2, 3, 5, 8, 13, 21]
        colors = color_gradient([BLUE, GREEN, YELLOW, ORANGE, RED, PURPLE, TEAL, PINK], len(fib_numbers))

        # Starting point
        current_origin = ORIGIN
        angle = 0
        points = []

        for i, f in enumerate(fib_numbers):
            # Draw the square
            square = Square(side_length=f, color=colors[i])
            square.move_to(current_origin + f/2*RIGHT + f/2*UP)
            self.play(Create(square), run_time=0.3)

            # Draw the quarter-circle arc inside the square
            arc = Arc(
                radius=f,
                start_angle=angle,
                angle=PI/2,
                color=WHITE,
                stroke_width=3
            ).move_arc_center_to(current_origin)
            self.play(Create(arc), run_time=0.3)

            # Add the top-right corner point for moving along later
            corner_point = current_origin + np.array([f, f, 0])
            points.append(corner_point)

            # Update origin for next square
            if angle == 0:
                current_origin += f * RIGHT
            elif angle == PI/2:
                current_origin += f * UP
            elif angle == PI:
                current_origin += f * LEFT
            elif angle == 3*PI/2:
                current_origin += f * DOWN

            angle += PI/2
            if angle >= 2*PI:
                angle -= 2*PI

        # Animate a dot moving along the spiral
        spiral_path = VMobject()
        spiral_path.set_points_as_corners([ORIGIN] + points)
        moving_dot = Dot(color=WHITE).move_to(spiral_path.points[0])
        self.add(moving_dot)
        self.play(MoveAlongPath(moving_dot, spiral_path, rate_func=linear, run_time=6))

        # Optional: animate a connecting line along the path
        line = always_redraw(lambda: Line(start=ORIGIN, end=moving_dot.get_center(), color=YELLOW))
        self.add(line)
        self.wait(1)
