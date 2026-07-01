import turtle

class Shape:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y 
        self.color = color
        
    def setup_pen(self):
        pen = turtle.Turtle()
        pen.speed(0)
        pen.penup()
        pen.goto(self.x, self.y)
        pen.pendown()
        pen.color(self.color)
        pen.begin_fill()
        return pen