from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, type):
        super().__init__()
        self.shape("square")
        self.pu()
        self.speed("fastest")
        self.color("white")
        self.shapesize(5,1)
        self.goto(-370 if type == "user" else 360,0)
        
    def down(self):
        new_y = self.ycor() - 20
        if self.ycor() >= -225:
            self.goto(self.xcor(), new_y)

    def up(self):
        new_y = self.ycor() + 20
        if self.ycor() <= 240:
            self.goto(self.xcor(), new_y)
