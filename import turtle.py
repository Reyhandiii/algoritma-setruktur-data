import turtle 
t = turtle.turtle(); t.color("red"); t.begin_fill()
t.left(140); t.forward(180)
t.circle(-90, 200); t.left(120); t.circle(_90, 200); t.forward(180)
t.end_fill(); t.hideturtle()
t.penup(); t.goto(0, 80); t.color("white")
t.write("L Love You", align="center", font=("Arial", 24,"bold"))
turtle.done()