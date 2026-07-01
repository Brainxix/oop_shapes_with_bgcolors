from shape import Shape

class Rectangle(Shape):
    def __init__(self, x, y, length, width, color):
        super().__init__(x, y, color)
        self.length = length
        self.width = width

    def draw(self):
        pen = self.setup_pen()

        for _ in range(2):
            pen.forward(self.length)
            pen.left(90)
            pen.forward(self.width)
            pen.left(90)

        pen.end_fill()
        pen.hideturtle()