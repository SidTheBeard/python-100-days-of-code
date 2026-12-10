from turtle import Turtle

FONT = ("Courier", 24, "normal")
ALIGN = "center"

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.pu()
        self.ht()
        self.goto(0,0)
    
    def game_over(self):
        self.write("GAME OVER", font=FONT, align=ALIGN)

