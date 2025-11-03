# P4LAB1B_RodriguezK.py
# Author: K.R.

import turtle

wn = turtle.Screen()
wn.bgcolor("white")

t = turtle.Turtle()
t.pensize(4)

for i in range(2):          

    t.pencolor("purple")

    t.left(90)
    t.forward(100)
    t.backward(50)
    t.right(45)
    t.forward(50)
    t.backward(50)
    t.right(90)
    t.forward(50)
    t.backward(50)
    t.left(135)

    t.penup()
    t.forward(80)
    t.pendown()
    t.pencolor("orange")

    t.left(90)
    t.forward(100)
    t.right(90)
    t.circle(-25, 180)
    t.left(135)
    t.forward(70)

    t.penup()
    t.right(90)
    t.forward(200)
    t.pendown()

t.hideturtle()
wn.mainloop()