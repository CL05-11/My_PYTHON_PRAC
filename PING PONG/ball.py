from turtle import Turtle
import random


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("circle")
        self.color("orange")
        self.x_move = 10
        self.y_move = 10
        self.timing = 0.1

    def moving_ball(self):
        x_new = self.xcor() + self.x_move
        y_new = self.ycor() + self.y_move
        self.goto(x_new, y_new)

    def y_bounce(self):
        self.y_move *= -1

    def x_bounce(self):
        self.x_move *= -1
        self.timing *= 0.9

    def reset_position(self):
        self.goto(0, 0)
        self.timing = 0.1
        self.x_bounce()
