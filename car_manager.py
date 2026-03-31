from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:

    def __init__(self):
        self.all_cars = []
        self.car_speed = STARTING_MOVE_DISTANCE
        self.spawn_counter = 0

    def create_car(self):
        self.spawn_counter += 1

        if self.spawn_counter > random.randint(4,8):   # adjust difficulty
            self.spawn_counter = 0
            new_car = Turtle("square")
            new_car.shapesize(1,2)
            new_car.penup()
            new_car.color(random.choice(COLORS))
            random_y = random.randint(-250,250)
            new_car.goto(300, random_y)
            self.all_cars.append(new_car)

    def move_car(self):
        for car in self.all_cars:
            car.backward(self.car_speed)

        self.all_cars = [car for car in self.all_cars if car.xcor() > -320]

    def level_up(self):
        self.car_speed += MOVE_INCREMENT