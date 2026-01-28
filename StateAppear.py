from turtle import Turtle
FONT_SIZE = ("Courier", 24, "normal")

class GameOver(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("black")


    def state_appear(self):
        self.write("", move=False, align="center", font=FONT_SIZE)