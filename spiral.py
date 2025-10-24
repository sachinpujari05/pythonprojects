import turtle
import colorsys

t = turtle.Turtle()
turtle.bgcolor("black")
t.speed(0)
n = 36
h = 0

for i in range(360):
    color = colorsys.hsv_to_rgb(h, 1, 1)
    t.color(color)
    t.forward(i * 2)
    t.right(59)
    h += 1/n

turtle.done()
