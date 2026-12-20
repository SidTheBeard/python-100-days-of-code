from tkinter import *

window = Tk()

window.title("GUI")
window.minsize(width=500, height=300)

label = Label(text="A Label", font=("Arial", 24, "bold"))
label.grid(column=0, row=0)

label["text"] = "New Label Text"


def button_click():
    print("I got clicked!")
    label["text"] = input.get()

button = Button(text="Click Me", command=button_click)
button.grid(column=1, row=1)

input = Entry(width=10)
input.grid(column=3, row=2)

button2 = Button(text="New Button")
button2.grid(column=2, row=0)

















window.mainloop()