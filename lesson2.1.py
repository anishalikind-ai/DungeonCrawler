import turtle

window = turtle.Screen()
window.title("Fun with Shapes")
window.bgcolor("#FF0000")
window.screensize(500, 600)

t = turtle.Turtle()
t.shape("classic")
t.color("blue")

t.begin_fill()
for i in range(5):
    t.right(72)
    t.forward(100)
t.end_fill()

t.penup()
t.left(90)
t.forward(200)
t.pendown()

t.begin_fill()
for i in range(6):
    t.right(60)
    t.forward(100)
t.end_fill()

turtle.done()

