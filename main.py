import turtle
import pandas as pd

score= 0
is_game_on =True
guess_list=[]
screen = turtle.Screen()
screen.title("US state Game")
image="blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data=pd.read_csv("50_states.csv")
state_list=data.state.to_list()
x_cors=data.x.to_list()
y_cors=data.y.to_list()

def guess_states():
    global score, is_game_on
    answer_state = (screen.textinput(title=f"{score}/50 States Correct", prompt="What's another state name?")).title()
    for i in range(0,len(state_list)):
        if answer_state in guess_list:
            break
        elif answer_state in state_list[i]:
            t = turtle.Turtle()
            t.penup()  # Lift the pen so it doesn't draw a line
            t.goto(x_cors[i], y_cors[i])
            t.pendown()
            t.write(state_list[i], font=("Arial", 8, "normal"))
            t.hideturtle()
            guess_list.append(answer_state)
            score+=1
        elif answer_state=="Exit":
            is_game_on=False
        else:
            is_game_on = True

while (len(guess_list) < len(state_list)) and is_game_on:
    guess_states()

states_to_learn=[i for i in state_list if i not in guess_list]

to_learn = pd.DataFrame(states_to_learn)
to_learn.to_csv("states_to_learn.csv")

# def get_mouse_click_coor(x,y):
#     print(x,y)
# turtle.onscreenclick(get_mouse_click_coor)
# turtle.mainloop()