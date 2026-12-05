from turtle import Screen
from paddle import Paddle
from scoreboard import Scoreboard
from ball import Ball
import time

GAME_POINT = 10

screen = Screen()
paddle = Paddle("user")
score = Scoreboard()
cpu = Paddle("cpu")
ball = Ball()

screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.tracer(0)
screen.colormode(255)
screen.listen()
screen.onkey(paddle.up, "Up")
screen.onkey(paddle.down, "Down")
screen.onkey(cpu.up, "w")
screen.onkey(cpu.down, "s")

playing = True

while playing:
    time.sleep(ball.pace)
    screen.update()
    ball.move()

    if ball.xcor() > 380:
        score.left_score()
        ball.reset()
    elif ball.xcor() < -380:
        score.right_score()
        ball.reset()
    
    if (ball.distance(cpu) < 70 or ball.distance(paddle) < 70) and (ball.xcor() < -340 or ball.xcor() > 330):
        ball.hit()

    if score.left == GAME_POINT or score.right == GAME_POINT:
        score.game_over()
        playing = False

screen.exitonclick()