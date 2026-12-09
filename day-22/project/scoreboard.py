from turtle import Turtle
FONT = ("Arial", 24, "bold")
ALIGN = "center"
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.left = 0
        self.right = 0
        self.color("white")
        self.ht()
        self.pu()
        self.goto(0, 270)
        self.refresh()
    
    def left_score(self):
        self.left += 1

    def right_score(self):
        self.right += 1

    def refresh(self):
        self.clear()
        self.write("Pong", False, font=FONT, align=ALIGN)
