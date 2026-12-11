from turtle import Turtle

FONT = ("Courier", 24, "normal")
ALIGN = "center"

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.pu()
        self.ht()
        self.goto(-230,270)
        self.update()

    def next_level(self):
        self.level += 1
        self.update()
    
    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", font=("Courier", 18, "bold"), align=ALIGN)\
        
    def update(self):
        self.clear()
        self.write(f"Level: {self.level}", font=FONT, align=ALIGN)


