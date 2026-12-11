import asyncio
import time
from turtle import Screen, Turtle
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

async def main():
    screen = Screen()
    screen.listen()
    screen.setup(width=600, height=600)
    screen.tracer(0)
    screen.delay(0)
    screen.colormode(255)
    manager = CarManager()
    s = Scoreboard()
    p = Player()
    finish_line = Turtle()
    finish_line.pu()
    finish_line.shape("square")
    finish_line.shapesize(stretch_wid=1, stretch_len=30)
    finish_line.goto(0, 250)
    screen.onkey(p.move_forward, "Up")
    screen.onkey(p.move_back, "Down")

    game_is_on = True

    while game_is_on:
        await asyncio.sleep(0.001)
        manager.move_cars()
        if p.ycor() >= 250:
            s.next_level()
            p.back_to_start()
        for car in manager.cars:
            if car.distance(p) < 25:
                s.game_over()
                manager.stop_cars()
                game_is_on = False
        else:
            await manager.add_cars()

        screen.update()

    screen.exitonclick()
asyncio.run(main())
