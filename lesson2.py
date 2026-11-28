import turtle

window = turtle.Screen()
window.title("Fun with Shapes")
window.bgcolor("#FF0000")
window.screensize(500, 600)

t = turtle.Turtle()
t.shape("classic")
t.color("blue")

t.begin_fill()
t.color("blue")
t.forward(100)
t.left(120)
t.forward(100)
t.left(120)
t.forward(100)
t.end_fill()
t.left(30)

t.begin_fill()
t.color("green")
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.end_fill()


t.left(90)
t.forward(100)
t.left(90)
t.forward(50)
t.begin_fill()
t.color("yellow")
t.left(90)
t.forward(50)
t.right(90)
t.forward(25)
t.right(90)
t.forward(50)
t.end_fill()


turtle.done()

