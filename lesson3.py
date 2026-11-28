import turtle,random

t = turtle.Turtle()

colors = ["red","purple","blue","green",'black']

t.speed(0)

for i in range(36):
    t.color(random.choice(colors))
    for i in range(6):
        t.forward(50)
        t.right(60)
    t.right(10)

turtle.done()