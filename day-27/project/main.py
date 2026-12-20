# Miles to KM Converter
from tkinter import *

def calculate(event=None):
    miles = input.get()
    calculatedLabel["text"] = int(miles) * 1.60934


window = Tk()
# window.minsize(width=600, height=300)
window.title("Miles to Kilometers Converter")

isEqualToLabel = Label(text="is equal to")
isEqualToLabel.grid(column=0, row=1)
kmLabel = Label(text="KM")
kmLabel.grid(column=2, row=1)
milesLabel = Label(text="Miles")
milesLabel.grid(column=2, row=0)
calculatedLabel = Label(text="0")
calculatedLabel.grid(column=1, row=1)
button = Button(text="Calculate", command=calculate)
button.grid(column=1, row=2)

input = Entry()
input.grid(column=1, row=0)
input.bind("<KeyRelease>", calculate)  # bind instead of an "oninput" param














window.mainloop()