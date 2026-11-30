import math
from turtle import Screen
import time
import sys
from snake import Snake
from food import Food
from scoreboard import Scoreboard

apples = []
playing = True
level = 1

snake = Snake()
food = Food()
score = Scoreboard()

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.right, "Right")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.off, "q")

starting_points = [(0,0), (-20,0), (-40,0)]
segs = []


while playing:
    speed = math.ceil(level * 0.1)
    snake.move()
    screen.update()
    time.sleep(0.1)
    if snake.head.distance(food) < 15:
        print("nom nom nom")
        food.refresh()
        score.increment()
        snake.extend()
        # score += 1
        
    if snake.has_collided():
        score.game_over()
        playing = False
    

screen.exitonclick()
