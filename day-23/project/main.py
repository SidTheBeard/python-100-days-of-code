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
    p = Player()
    finish_line = Turtle()
    finish_line.pu()
    finish_line.shape("square")
    finish_line.width(1)
    finish_line.shapesize(stretch_wid=0.5, stretch_len=30)
    finish_line.goto(0, 250)
    screen.onkey(p.move_forward, "Up")
    screen.onkey(p.move_back, "Down")

    game_is_on = True

    s = Scoreboard()
    while game_is_on:
        await asyncio.sleep(0.1)
        manager.move_cars()
        if p.is_at_finish_line():
            s.next_level()
            manager.level_up()
            p.back_to_start()
        for car in manager.cars:
            if car.xcor() < -300:
                car.ht()
                manager.remove_car(car, screen)

            if car.distance(p) < 25:
                manager.stop_cars()
                s2 = Turtle()
                s2.pu()
                s2.ht()
                s2.goto(0,-280)
                s2.write("GAME OVER", font=("Courier", 28, "bold"), align="center")
                s2.forward(0)

                game_is_on = False
        else:
            await manager.add_cars()

        screen.update()

    screen.exitonclick()
asyncio.run(main())
