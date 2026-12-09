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
        
    def game_over(self):
        if self.left > self.right:
            self.left_win()
        elif self.right > self.left:
            self.right_win()
    
    def left_score(self):
        self.left += 1
        self.refresh()
    
    def left_win(self):
        self.goto(0,0)
        self.write("Left Side Wins!", False, font=FONT, align=ALIGN)

    def right_score(self):
        self.right += 1
        self.refresh()

    def right_win(self):
        self.goto(0,0)
        self.write("Right Side Wins!", False, font=FONT, align=ALIGN)

    def refresh(self):
        self.clear()
        self.goto(0, 270)
        self.write("Pong", False, font=FONT, align=ALIGN)
        self.goto(-100, 200)
        self.write(self.left, False, font=("Arial", 50, "bold"), align=ALIGN)
        self.goto(100, 200)
        self.write(self.right, False, font=("Arial", 50, "bold"), align=ALIGN)
