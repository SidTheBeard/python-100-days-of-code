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