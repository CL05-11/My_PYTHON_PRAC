# Building a pong game
from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Score
import time

s = Screen()
s.bgcolor("black")
s.setup(width=900, height=600)
s.title("Pong")
s.tracer(0)
r_paddle = Paddle((400, 0))
r_paddle.color("red")
r_paddle.setheading(180)
l_paddle = Paddle((-400, 0))
l_paddle.color("blue")
ball = Ball()
score = Score()
s.listen()
s.onkey(r_paddle.go_up, "Up")
s.onkey(r_paddle.go_down, "Down")
s.onkey(l_paddle.go_up, "w")
s.onkey(l_paddle.go_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.timing)
    ball.moving_ball()
    s.update()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.y_bounce()
    if (ball.distance(r_paddle) < 50 or ball.distance(l_paddle) < 50) and (ball.xcor() > 370 or ball.xcor() < -370):
        ball.x_bounce()
    if ball.xcor() > 430:
        ball.reset_position()
        score.calculating_l_score()
    if ball.xcor() < -430:
        ball.reset_position()
        score.calculating_r_score()

s.exitonclick()
