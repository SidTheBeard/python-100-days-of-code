import math
import turtle as t
import time
import sys
from snake import Snake

apples = []
playing = True
level = 1

def turn_down():
    global level
    snake.setheading(270)
    # snake.setheading(270)
    # snake.forward(15)
    # snake2.setheading(270)
    # snake.forward(15)
    # snake2.forward(10)
    # snake3.setheading(270)
    # snake.forward(5)
    # snake2.forward(10)
    # snake3.forward(5)
    level += 1
    print(level)
    # snake.forward(10)

def turn_up():
    global level
    snake.setheading(90)
    # snake.forward(20)
    # snake2.forward(20)
    # snake3.forward(20)
    # snake2.setheading(90)
    # snake2.forward(20)
    # snake2.forward(20)
    # snake3.forward(20)
    # snake3.setheading(90)
    # snake.forward(20)
    # snake2.forward(20)
    # snake3.forward(20)
    level += 1
    print(level)
    # snake.forward(10)

def turn_left():
    global level
    snake.setheading(180)
    # snake.setheading(180)
    # snake.forward(15)
    # snake2.setheading(180)
    # snake.forward(15)
    # snake2.forward(10)
    # snake3.setheading(180)
    # snake.forward(5)
    # snake2.forward(10)
    # snake3.forward(5)
    level += 1
    print(level)
    # snake.forward(10)

def turn_right():
    global level
    snake.setheading(0)
    # snake.setheading(0)
    # snake.forward(15)
    # snake2.setheading(0)
    # snake.forward(15)
    # snake2.forward(10)
    # snake3.setheading(0)
    # snake.forward(5)
    # snake2.forward(5)
    # snake3.forward(5)
    level += 1
    print(level)
    # snake.forward(10)

def off():
    playing = False
    sys.exit()

screen = t.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
screen.listen()

starting_points = [(0,0), (-20,0), (-40,0)]
segs = []

snake = Snake()

while playing:
    speed = math.ceil(level * 0.1)
    snake.move()
    screen.onkey(snake.up, "Up")
    screen.onkey(snake.right, "Right")
    screen.onkey(snake.down, "Down")
    screen.onkey(snake.left, "Left")
    screen.onkey(snake.off, "q")
    screen.update()
    time.sleep(0.1)
    

screen.exitonclick()
