import turtle
square = turtle.Turtle()
side_length = 70
num_sides = 4
angle = 360 / num_sides
for i in range(num_sides):
    square.forward(side_length)
    square.right(angle)
