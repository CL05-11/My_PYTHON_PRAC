# python high order functions and event listeners
# Task1 - Make an Etch Sketch App
# requirements - W = Forwards , S = Backwards, A= Counter-Clockwise, D= Clockwise, C = clear drawing and put back turtle at center
import random
import turtle
from turtle import Turtle, Screen

s = Screen()
# def move_forwards():
#     tim.forward(100)
# def move_backwards():
#     tim.backward(100)
# def counter():
#     new_heading = tim.heading() + 10
#     tim.setheading(new_heading)
# def clock():
#     new_heading = tim.heading() - 10
#     tim.setheading(new_heading)
# def clear():
#     tim.clear()
#     tim.penup()
#     tim.home()
#     tim.pendown()
#
# s = Screen()
# s.listen()
# s.onkey(key="w", fun=move_forwards)
# s.onkey(key="s", fun=move_backwards)
# s.onkey(key="a", fun=counter)
# s.onkey(key="d", fun=clock)
# s.onkey(key="c", fun=clear)
s.setup(width=500, height=400)
is_race_on = True
user_bet = s.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
colors = ['red', "purple", "blue", "green", "yellow", "pink"]
# creating 6 turtle objects
intial_pos = 150
all_turtles = []
for i in range(0, 6):
    positions = intial_pos - 60
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[i])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=intial_pos)
    all_turtles.append(new_turtle)
    intial_pos = positions
while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print("You won! the race and bet!")
            else:
                print(f"You lose! The {winning_color} turtle is the winner!")
            is_race_on = False
        turtle.forward(random.randint(0, 10))

s.exitonclick()
