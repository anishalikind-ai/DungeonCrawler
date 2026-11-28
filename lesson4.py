import turtle,random

t = turtle.Turtle()
t.color("blue")

t1 = turtle.Turtle()
t1.color("green")

t2 = turtle.Turtle()
t2.color("purple")

t3 = turtle.Turtle()
t3.color("orange")

t4 = turtle.Turtle()
t4.color("yellow")


window = turtle.Screen()
window.bgcolor('red')
window.screensize(450, 450)

t.penup()
t.goto(-350,300)
t.pendown()
t.right(90)
t.forward(500)
t.left(90)
t.penup()
t.goto(350,300)
t.right(90)
t.pendown()
t.forward(500)

t1.penup()
t1.goto(-350,200)
t2.penup()
t2.goto(-350,100)
t3.penup()
t3.goto(-350,0)
t4.penup()
t4.goto(-350,-100)

winner = None
while not winner:
    t1.forward(random.randint(5,15))
    t2.forward(random.randint(5,15))
    t3.forward(random.randint(5,15))
    t4.forward(random.randint(5,15))
    if t1.xcor() >= 350:
        winner = "T1"
        break
    if t2.xcor() >= 350:
        winner = "T2"
        break
    if t3.xcor() >= 350:
        winner = "T3"
        break
    if t4.xcor() >= 350:
        winner = "T4"
        break
t.penup()
t.goto(100,100)
t.pendown()
t.write(f"Winner is {winner}", font = ("Arial",36,"bold","italic"))

turtle.done()