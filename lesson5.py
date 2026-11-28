import turtle

window = turtle.Screen()
window.bgcolor("purple")
window.setup(800,800)
t = turtle.Turtle()
e = turtle.Turtle()
t.color("green")
e.color("red")


e.penup()
e.goto(200,300)

def move_right():
    t.setheading(0)
    if t.xcor() > 400:
        t.setx(400)
    t.forward(20)

def move_left():
    t.setheading(180)
    if t.xcor() < -400:
        t.setx(-400)
    t.forward(20)
def move_up():
    t.setheading(90)
    if t.ycor() > 400:
        t.sety(400)
    t.forward(20)
def move_down():
    t.setheading(270)
    if t.ycor() < -400:
        t.sety(-400)
    t.forward(20)


window.listen()
window.onkey(move_right,"Right")
window.onkey(move_left,"Left")
window.onkey(move_up,"Up")
window.onkey(move_down,"Down")

while t.distance(e) > 20:
    if e.xcor() > t.xcor():
        e.setx(e.xcor() - 2)
    if e.xcor() < t.xcor():
            e.setx(e.xcor() + 2)
    if e.ycor() > t.ycor():
        e.sety(e.ycor() - 2)
    if e.ycor() < t.ycor():
        e.sety(e.ycor() + 2)
t.hideturtle()
e.hideturtle()
t.penup()
t.goto(-150,0)
t.write("Enemy caught you!", font = ("Arial", 36))
turtle.done()