import random
from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.pu()
        self.shape("circle")
        self.color("white")
        self.speed("slowest")
        self.goto(-300, 200)
        self.x_move = 10
        self.y_move = 10
        self.pace = 0.1
    
    def has_collided(self):
        if self.ycor() > 280 or self.ycor() < -280:
            self.bounce()

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)
        self.has_collided()

    def bounce(self):
        self.y_move *= -1
        
    def hit(self):
        self.x_move *= -1
        rand_r = random.randint(50, 200)
        rand_g = random.randint(50, 200)
        rand_b = random.randint(50, 200)
        self.pace *= 0.9

        self.color((rand_r, rand_g, rand_b))
    
    def set_pace(self, pace):
        self.pace(pace)
    def reset(self):
        self.goto(0,0)
        self.pace = 0.1
        self.hit()
