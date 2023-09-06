from turtle import Turtle


class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.r_score = 0
        self.l_score = 0
        self.writing_score()

    def writing_score(self):
        self.clear()
        self.goto(-100,250)
        self.color("blue")
        self.write(f"Score = {self.l_score}", align="center", font=("Arial", 24, "normal"))
        self.goto(100,250)
        self.color("red")
        self.write(f"Score = {self.r_score}", align="center", font=("Arial", 24, "normal"))

    def calculating_r_score(self):
        self.r_score += 1
        self.writing_score()

    def calculating_l_score(self):
        self.l_score += 1
        self.writing_score()
