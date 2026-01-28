from turtle import Turtle

FONT_SIZE = ("Courier", 14, "normal")

class MoveTurtle(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("black")

    def state_appear(self, state_name, x, y):
        self.goto(x,y)
        self.write(state_name, move=False, align="center", font=FONT_SIZE)