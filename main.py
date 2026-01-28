import turtle
import pandas as pd
from sys import set_coroutine_origin_tracking_depth

data = pd.read_csv("50_states.csv")
state = data["state"]
data_x = data["x"]
data_y = data["y"]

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

answer_state = screen.textinput(title=title_update(user_score), prompt="What's another state's name?")

is_playing = True
while is_playing:


# def get_mouse_click_coor(x, y):
#     print(x,y)

# turtle.onscreenclick(get_mouse_click_coor)
# turtle.mainloop()

screen.exitonclick()