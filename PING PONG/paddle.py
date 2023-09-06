from turtle import Turtle


class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.penup()
        self.shape("turtle")
        self.shapesize(5, 2)
        self.color("white")
        self.goto(position)

    def go_up(self):
        y = self.ycor() + 30
        self.goto(self.xcor(), y)

    def go_down(self):
        y = self.ycor() - 30
        self.goto(self.xcor(), y)
