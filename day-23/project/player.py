from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("black")
        self.setheading(90)
        self.pu()
        self.back_to_start()
        
    def back_to_start(self):
        self.goto(0,-280)
        
    def is_at_finish_line(self):
        return self.ycor() >= FINISH_LINE_Y

    def move_forward(self):
        self.forward(MOVE_DISTANCE)

    def move_back(self):
        self.forward(MOVE_DISTANCE * -1)