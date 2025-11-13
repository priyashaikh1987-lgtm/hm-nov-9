import turtle
turtle.Screen().bgcolor("red")
turtle.Screen().setup(300,400)
square = turtle.Turtle()
ns = 4
sl = 70
angle = 360 / 4
for i in range(ns):
    square.forward(sl)
    square.right(angle)
turtle.done()