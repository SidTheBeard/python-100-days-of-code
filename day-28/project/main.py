import math
from tkinter import *
import time
CHECK_MARK = "✓"
count = 5
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
session_count = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 

# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer(interval=5):
    global session_count
    session_count += 1
    if session_count % 2 == 0:
        timerLabel.config(text="Break")
        if session_count % 8 == 0:
            time = LONG_BREAK_MIN * 60
            timerLabel.config(text="Break", fg=RED)
        else:
            time = SHORT_BREAK_MIN * 60
            timerLabel.config(text="Break", fg=PINK)
    else:
        timerLabel.config(text="Work", fg=GREEN)
        time = WORK_MIN * 60

    count_down(time)
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    global timer
    min = math.floor(count / 60)
    secs = count % 60
    if secs < 10:
        secs = f"0{secs}"
    canvas.itemconfig(timerText, text=f"{min}:{secs}")
    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        currentChecks = completedLabel["text"]
        timerLabel["text"] = "Timer"
        completedLabel["text"] = currentChecks + CHECK_MARK
        start_timer()


def reset():
    global timer
    global session_count
    session_count = 0
    timerLabel.config(text="Timer")
    canvas.itemconfig(timerText, text="00:00")
    completedLabel.config(text="")
    window.after_cancel(timer)
# ---------------------------- UI SETUP ------------------------------- #


window = Tk()
window.title("Pomodoro Timer")
window.config(padx=100, pady=50, bg=YELLOW)


timerLabel = Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 50, "bold"))
timerLabel.grid(column=1, row=0)

completedLabel = Label(text="", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 50, "bold"))
completedLabel.grid(column=1, row=3)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato)
timerText = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

startButton = Button(text="Start", highlightbackground=YELLOW, width=10, height=2, command=start_timer)
startButton.grid(column=0, row=2)

resetButton = Button(text="Reset", highlightbackground=YELLOW, width=10, height=2, command=reset)
resetButton.grid(column=2, row=2)

window.mainloop()