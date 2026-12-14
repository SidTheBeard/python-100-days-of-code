import os
from turtle import Turtle

ALIGN = "center"
FONT = ("Arial", 24, "bold")
HIGH_SCORE_PATH = "high_score.txt"
file = open(HIGH_SCORE_PATH,)
# fd = os.open(HIGH_SCORE_PATH, os.O_CREAT | os.O_RDWR, 0o644)
# os.lseek(fd, 0, os.SEEK_SET)
# data = os.read(fd, 2)
# record_score = int.from_bytes(data, "big") if len(data) == 2 else 0
record_score = int(file.read())
file.close()

print(record_score)
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = record_score
        self.ht()
        self.pu()
        self.color("white")
        self.goto(0, 270)
        self.refresh()

    def increment(self):
        self.score += 1
        if self.score > self.high_score:
            self.high_score = self.score
        self.refresh()
        
    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align=ALIGN, font=FONT)
        
        if self.score > record_score:
            with open(HIGH_SCORE_PATH, mode="w") as file:
                file.write(str(self.high_score))
            # try:
                # os.lseek(fd, 0, os.SEEK_SET)  # ← rewind to byte 0
                # os.write(fd, self.high_score.to_bytes(2, "big"))
            # finally:
                # os.close(fd)  # always close to avoid leaking descriptors

    def refresh(self):
        self.clear()
        self.write(f"Score: {self.score}      High Score: {self.high_score}", False, align=ALIGN, font=FONT)
