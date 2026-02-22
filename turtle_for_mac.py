import turtle
import time
import random
import os

#Screen_ayarları
back_ground = turtle.Screen()
back_ground.bgcolor("DarkViolet")
back_ground.title("Catch the Turtle")

#Turtle_ayarları
myTurtle = turtle.Turtle()
myTurtle.shape("turtle")
myTurtle.color("gold")
myTurtle.shapesize(2.5,2.5,2.5)

#Timer_turtle
timer = turtle.Turtle()
timer.hideturtle()
timer.penup()
timer.goto(0, 240)
timer.color("white")

#Score_settings
score = turtle.Turtle()
score.hideturtle()
score.penup()
score.goto(0,280)
score.color("turquoise")

game_over = False
sayac = 0
start_time = time.time()

def beep_sound():

    os.system("osascript -e 'beep' &")

def turtle_movement():
    if game_over:
        return

    myTurtle.hideturtle()
    myTurtle.penup()

    x = random.randint(-350, 350)
    y = random.randint(-250, 200)
    myTurtle.goto(x, y)

    myTurtle.showturtle()

    back_ground.ontimer(turtle_movement, 550)


def score_board():

    score.clear()
    score.write(f"Score: {sayac}", align="center", font=("Arial",20,"bold"))

def click(x,y):

    global sayac
    if not game_over:
        
        sayac += 1
        beep_sound()
        score_board()

def countdown():
    global game_over
    timer.clear()

    gecen_sure = int(time.time() - start_time)
    kalan = 15 - gecen_sure

    if kalan >= 0 :
        timer.write(f"Time: {kalan}", align="center", font=("Arial", 20, "bold"))
        back_ground.ontimer(countdown, 1000)
    else:
        timer.write("Game Over!",align="center",font=("Arial",20,"bold"))
        game_over = True
        myTurtle.hideturtle()

myTurtle.onclick(click)

score_board()
countdown()
turtle_movement()

back_ground.mainloop()