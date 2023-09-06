# from turtle import Turtle, Screen
#
# # to import all objects of the turtle module - from turtle import *
#
# timmy = Turtle()
# timmy.shape("turtle")
#
#
# # # Drawing a square
# # for i in range(4):
# #     timmy.forward(100)
# #     timmy.right(90)
#
# # Draw a dashed line
# # for _ in range(10):
# #     # # by changing pen color
# #     # timmy.pencolor("black")
# #     # timmy.forward(10)
# #     # timmy.pencolor("white")
# #     # timmy.forward(10)
# #     # # by changing turtle colout
# #     # timmy.forward(10)
# #     # timmy.color("white")
# #     # timmy.forward(10)
# #     # timmy.color("black")
# #     # by doing penup and pen down
# #     # timmy.forward(10)
# #     # timmy.penup()
# #     # timmy.forward(10)
# #     # timmy.pendown()
#
# # # generate different shapes
# # for i in range(3, 11):
# #     angle = 360 / i
# #     for j in range(i):
# #         timmy.forward(100)
# #         timmy.right(angle)
#
# # draw a spirograph
#
# timmy.speed("fastest")
# for _ in range(int(360/5)):
#    timmy.circle(90)
#    timmy.left(5)
#
# screen = Screen()
# screen.exitonclick()
import random
import turtle
from turtle import Turtle, Screen

# import colorgram
#
# colors = colorgram.extract('spot.jpg', 100)
# color_panel = []
# for coloring in colors:
#     r = coloring.rgb.r
#     g = coloring.rgb.g
#     b = coloring.rgb.b
#     rgb = (r, g, b)
#     color_panel.append(rgb)
#
# print(color_panel)
turtle.colormode(255)
timmy = Turtle()
timmy.shape("turtle")
timmy.speed('fastest')
color_panel = [(139, 164, 184), (27, 114, 171), (202, 141, 167), (237, 213, 67), (219, 157, 89), (22, 136, 66),
               (139, 21, 37), (124, 72, 94), (185, 176, 26), (70, 30, 37), (182, 73, 41), (225, 170, 197), (52, 36, 34),
               (232, 83, 40), (39, 174, 99), (108, 190, 136), (9, 107, 64), (29, 169, 185), (181, 95, 112),
               (38, 37, 43), (239, 216, 8), (188, 184, 210), (158, 207, 215), (152, 214, 174), (240, 169, 154),
               (105, 41, 39), (116, 120, 162), (71, 53, 93), (15, 100, 104), (4, 81, 21)]
timmy.hideturtle()
timmy.penup()
timmy.setheading(225)
timmy.forward(500)
timmy.setheading(0)
total_dots = 360
count_dots = 0
for _ in range(total_dots):
    timmy.dot(15, random.choice(color_panel))
    timmy.forward(30)
    count_dots += 1
    if count_dots % 24 == 0:
        timmy.left(90)
        timmy.forward(50)
        timmy.left(90)
        timmy.forward(720)
        timmy.setheading(0)

screen = Screen()
screen.exitonclick()
