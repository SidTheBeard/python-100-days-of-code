from turtle import Turtle
ALIGN = "center"
FONT = ("Arial", 24, "bold")
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.ht()
        self.pu()
        self.color("white")
        self.goto(0, 270)
        self.refresh()

    def increment(self):
        self.score += 1
        self.refresh()
        
    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align=ALIGN, font=FONT)

    def refresh(self):
        self.clear()
        self.write(f"Score: {self.score}", False, align=ALIGN, font=FONT)
