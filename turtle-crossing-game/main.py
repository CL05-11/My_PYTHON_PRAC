import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.listen()
screen.tracer(0)
player = Player()
car = CarManager()
scoreboard = Scoreboard()
screen.onkey(player.move_up, "Up")
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    scoreboard.level_write()
    car.create_car()
    car.move_cars()
    if player.ycor() > player.finish_line():
        player.start()
        scoreboard.level_up()
        car.speed_increment()
    for cars in car.all_cars:
        if cars.distance(player) < 20:
            scoreboard.game_over()
            game_is_on = False

screen.exitonclick()
