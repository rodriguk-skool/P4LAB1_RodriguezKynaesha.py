# P4LAB1A_rodriguezK.py
# Author: K.R.

import turtle

wn = turtle.Screen()         
wn.bgcolor("lightyellow")     

t = turtle.Turtle()
t.pensize(3)
t.pencolor("blue")

for i in range(2):           
    for x in range(4):
        t.forward(100)
        t.left(90)

    # draw triangle
    t.pencolor("green")
    for x in range(3):
        t.forward(100)
        t.left(120)

    t.penup()
    t.forward(150)
    t.pendown()
    t.pencolor("blue")       

t.hideturtle()
wn.mainloop()      