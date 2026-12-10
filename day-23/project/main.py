import asyncio
import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

async def main():
    screen = Screen()
    screen.listen()
    screen.setup(width=600, height=600)
    screen.tracer(0)
    screen.colormode(255)
    manager = CarManager()
    s = Scoreboard()
    p = Player()

    game_is_on = True

    while game_is_on:
        time.sleep(0.001)
        manager.move_cars()
        screen.update()
        screen.onkey(p.move, "Up")
        for car in manager.cars:
            if car.distance(p) < 35:
                s.game_over()
                manager.stop_cars()
                game_is_on = False
        else:
            await manager.add_cars()

    screen.exitonclick()
asyncio.run(main())
