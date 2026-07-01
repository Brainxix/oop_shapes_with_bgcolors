import turtle
import random

from square import Square
from rectangle import Rectangle
from triangle import Triangle
from hexagon import Hexagon
from octagon import Octagon

screen = turtle.Screen()

bg_colors = [
    "white", "lightblue", "lightgreen",
    "lightyellow", "lavender", "pink"
]

screen.bgcolor(random.choice(bg_colors))
screen.title("Random Shapes")

colors = [
    "red", "blue", "green", "yellow",
    "purple", "orange", "cyan", "brown"
]

shapes = [
    Square(
        random.randint(-300, 250),
        random.randint(-250, 250),
        random.randint(40, 80),
        random.choice(colors)
    ),

    Rectangle(
        random.randint(-300, 250),
        random.randint(-250, 250),
        random.randint(50, 100),
        random.randint(30, 70),
        random.choice(colors)
    ),

    Triangle(
        random.randint(-300, 250),
        random.randint(-250, 250),
        random.randint(40, 80),
        random.choice(colors)
    ),

    Hexagon(
        random.randint(-300, 250),
        random.randint(-250, 250),
        random.randint(30, 70),
        random.choice(colors)
    ),

    Octagon(
        random.randint(-300, 250),
        random.randint(-250, 250),
        random.randint(30, 70),
        random.choice(colors)
    )
]

random.shuffle(shapes)

for shape in shapes:
    shape.draw()

screen.mainloop()