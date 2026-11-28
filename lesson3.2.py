import turtle

t = turtle.Turtle()

colors = ['blue','black','red','yellow','green']

positions = [(-120,0),(0,0),(120,0),(-60,-60),(60,-60)]

for i in range(5):
    t.penup()
    t.color(colors[i])
    t.goto(positions[i])
    t.pendown()
    t.circle(60)

turtle.done()