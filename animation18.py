import turtle

#Screen
s = turtle.Screen()
s.setup(630, 700, startx=400, starty=0)
s.bgcolor("black")

#Turtle
t = turtle.Turtle()
t.color("cyan")
t.speed(0)
t.penup()
t.goto(0, 150)
t.pendown()

a = 0
b = 0

while True:
    t.forward(a)
    t.right(b)
    
    a += 3
    b += 1

    if b == 204:
        break
t.hideturtle()
turtle.done()