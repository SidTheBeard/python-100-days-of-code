from turtle import Screen, Turtle
import pandas

state_data = pandas.read_csv("./50_states.csv")
states = state_data.state.to_list()

screen = Screen()
screen.setup(width=725, height=490)
screen.bgpic("./blank_states_img.gif")

playing = True
correct = []


def end_game():
    diff_states = []
    for state in states:
        if state not in correct:
            diff_states.append(state)
    diff_states = pandas.DataFrame(diff_states)
    diff_states.to_csv("./states_to_learn.csv")

while playing:
    print(correct)
    answer = screen.textinput("Guess The State" if len(correct) == 0 else f"{len(correct)}/50 Correct", "Enter a state name")
    if answer == None or answer.title() == "Exit":
        playing = False
        end_game()
    elif answer.title() in states and answer.title() not in correct:
        answer = answer.title()
        state = state_data[state_data.state == answer]
        print(state)
        correct.append(answer)
        print(state.state)
        marker = Turtle()
        marker.pu()
        marker.ht()
        marker.goto(state.x.item(), state.y.item())
        marker.write(answer, False)
        

end_game()
screen.exitonclick()
