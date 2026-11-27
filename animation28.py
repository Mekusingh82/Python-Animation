import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colorful Flower Animation")
screen.setup(800, 800)
screen.tracer(0)

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)
pen.hideturtle()

hue = 0

for i in range(180):
    color = colorsys.hsv_to_rgb(hue, 1, 1)
    pen.color(color)

    pen.circle(150)
    pen.left(10)
    pen.circle(150)
    pen.left(10)

    hue += 0.005
    screen.update()

turtle.done()