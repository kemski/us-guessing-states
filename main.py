import turtle
import pandas as pd
from StateAppear import MoveTurtle
from sys import set_coroutine_origin_tracking_depth

data = pd.read_csv("50_states.csv")
state = data["state"].tolist()
data_x = data["x"]
data_y = data["y"]

state_typing = MoveTurtle()

screen = turtle.Screen()

screen.title("US States Game")
image = "blank_states_img.gif"
turtle.addshape(image)
turtle.shape(image)

user_score = 0

def title_update(u_score):
    if u_score <= 0:
        return "Guess the State"
    else:
        return f"{u_score}/50"
user_guesses = []
is_playing = True
while is_playing:
    answer_state = screen.textinput(title=title_update(user_score), prompt="What's another state's name?")
    print(answer_state)
    if answer_state in state and answer_state not in user_guesses:
        user_score+=1
        user_guesses.append(answer_state)
        row = data[data["state"] == f"{answer_state}"]
        x = int(row["x"].values[0])
        y = int(row["y"].values[0])
        state_typing.state_appear(answer_state,x,y)

    elif answer_state in user_guesses:
        turtle.textinput("Wpisywałeś już nazwę tego stanu", "Operacja zakończona.\nKliknij OK")
    else:
        turtle.textinput("Taki Stan Nie istnieje", "Operacja zakończona.\nKliknij OK")

# def get_mouse_click_coor(x, y):
#     print(x,y)

# turtle.onscreenclick(get_mouse_click_coor)
# turtle.mainloop()

screen.exitonclick()