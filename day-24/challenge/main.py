

with open("./Input/Names/invited_names.txt", encoding="utf-8") as f:
    for line in f:
        name = line.strip()
        print(f"Name: {name}")
        
        with open("./Input/Letters/starting_letter.txt", encoding="utf-8") as f:
            msg = "".join(f.readlines())
            new_msg = msg.replace("[name]", name)
            

        with open(f"./Output/ReadyToSend/letter_for_{name}.docx", mode="w") as completed_letter:
            completed_letter.write(new_msg)
            