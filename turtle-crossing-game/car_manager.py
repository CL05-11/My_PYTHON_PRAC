import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 5


class CarManager:
    def __init__(self):
        self.all_cars = []
        self.speed_car = STARTING_MOVE_DISTANCE

    def create_car(self):
        random_car = random.randint(1, 6)
        if random_car == 1:
            car = Turtle()
            car.penup()
            car.color(COLORS[random.randint(0, 5)])
            car.shape("square")
            car.shapesize(stretch_wid=1, stretch_len=2)
            y_cor = random.randint(-250, 250)
            car.goto(300, y_cor)
            self.all_cars.append(car)

    def move_cars(self):
        for car in self.all_cars:
            car.backward(self.speed_car)

    def speed_increment(self):
        self.speed_car += MOVE_INCREMENT


