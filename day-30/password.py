import json
from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip

LABEL_FONT = ("Arial", 12, "bold")
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = randint(8, 10)
    nr_symbols = randint(2, 4)
    nr_numbers = randint(2, 4)

    password_letters = [choice(letters) for _ in range(randint(8,10))]

    password_numbers = [choice(numbers) for _ in range(randint(2,4))]

    password_symbols = [choice(symbols) for _ in range(randint(2,4))]

    password_list = password_letters + password_numbers + password_symbols
    shuffle(password_list)

    password = "".join(password_list)

    print(password)
    passwordInput.delete(0,END)
    passwordInput.insert(0, password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = websiteInput.get()
    password = passwordInput.get()
    email = emailInput.get()
    
    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }
    
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Plesase make sure you haven't left any fields empty")
    else:
        try:
            with open("data.json", "r") as f:
                data = json.load(f)
        except FileNotFoundError:
            print("That file doesn't exist, creating it")
            with open("data.json", "w") as f:
                json.dump(new_data, f, indent=4)
        else:
            data.update(new_data)

            with open("data.json", "w") as f:
                json.dump(data, f, indent=4)
        finally:
            websiteInput.delete(0,END)
            passwordInput.delete(0,END)

def search():
    website = websiteInput.get()
    try:
        with open("data.json") as f:
            data = json.load(f)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No Data File Found")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
            print(data[website])
        else:
            messagebox.showinfo(title=website, message=f"No details for {website} exist")
            


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)


canvas = Canvas(width=200, height=200)
logo = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo)
canvas.grid(column=1, row=0)

websiteLabel = Label(text="Website:", font=LABEL_FONT)
websiteLabel.grid(column=0, row=1)

emailLabel = Label(text="Email/Username:", font=LABEL_FONT)
emailLabel.grid(column=0, row=2)

passwordLabel = Label(text="Password:", font=LABEL_FONT)
passwordLabel.grid(column=0, row=3)

websiteInput = Entry(width=21)
websiteInput.grid(column=1, row=1)
websiteInput.focus()

emailInput = Entry(width=35)
emailInput.grid(column=1, row=2, columnspan=2)
emailInput.insert(END, "spam.receiver.2024@gmail.com")
passwordInput = Entry(width=21)
passwordInput.grid(column=1, row=3)

searchButton = Button(text="Search", width=10, command=search)
searchButton.grid(column=2, row=1)

passwordButton = Button(text="Generate", width=10, command=generate)
passwordButton.grid(column=2, row=3)

addButton = Button(text="Add", width=33, command=save)
addButton.grid(column=1, row=4, columnspan=2)

window.mainloop()
