import asyncio

import turtle as t
import time
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager:
    def __init__(self):
        self.cars = []
        self.movement = MOVE_INCREMENT
    
    async def add_cars(self, amount=1):
        rand_chance = random.randint(1,6)
        if rand_chance == 1:
            rand_color = random.randint(0, len(COLORS)-1)
            y = random.randint(-250, 250)
            new_car = t.Turtle()
            new_car.pu()
            new_car.shape("square")
            new_car.speed("fastest")
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.color(COLORS[rand_color])
            new_car.setheading(180)
            new_car.goto(280, y)
            
            self.cars.append(new_car)
        # await asyncio.sleep(0.25)
        
    def level_up(self):
        self.movement += MOVE_INCREMENT

    def remove_car(self, car, screen):
        car.clear()
        screen.getcanvas().delete(car.items)
        self.cars.remove(car)
        del car

    def move_cars(self):
        for car in self.cars:
            car.forward(self.movement)

    def stop_cars(self):
        self.movement = 0