from shape import Shape

class Triangle(Shape):
    def __init__(self, x, y, size, color):
        super().__init__(x, y, color)
        self.size = size

    def draw(self):
        pen = self.setup_pen()

        for _ in range(3):
            pen.forward(self.size)
            pen.left(120)

        pen.end_fill()
        pen.hideturtle()