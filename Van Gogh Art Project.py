# 1.1.9 Art Project of Van Gogh
from tkinter import Image
import turtle as trtl
painter = trtl.Turtle()


# Creat background of sky
wn = trtl.Screen()
wn.bgcolor("mediumblue")
painter.speed(0)
wn.addshape("ezgif-8a7a5373270cb075.gif")

# Draw the moon and its glow
painter.penup()
painter.goto(100, 50)
painter.pendown()
painter.color("#7197DE")
painter.begin_fill()
painter.circle(150)
painter.end_fill()
painter.penup()
painter.goto(100, 130)
painter.pendown()
painter.color("white")
painter.begin_fill()
painter.circle(75)
painter.end_fill()

# Draw the wheat background
painter.penup()
painter.goto(-200, -100)
painter.pendown()
painter.color("gold")
painter.begin_fill()
painter.forward(1000)
painter.right(90)
painter.forward(500)
painter.right(90)
painter.forward(1500)
painter.right(90)
painter.forward(500)
painter.end_fill()

# set up path
painter.pencolor("sienna")
painter.fillcolor("sienna")

# Draw pathway
painter.penup()
painter.goto(-150, -500)
painter.pendown()
painter.right(90)
painter.begin_fill()
painter.forward(100)
painter.circle(340, 100)
painter.left(80)
painter.forward(100)
painter.left(90)
painter.circle(-180, 90)
painter.circle(200, 180)
painter.end_fill()

# Set up pen for grass detail
painter.penup()
painter.goto(-200, -100)
painter.pendown()
painter.pencolor("#E69717")
xcor = [-450, -350, -150, 0, -300, 400, 350, -225, -175, -125, 325, 375, 325, -220, 300, -110, -470, 290]
ycor = [-350, -275, -100, -125, -150, -175, -350, -225, -250, -275, -300, -325, -250, -300, -225, -250, -250, -100]

# Draw grass detail
angle = 180
for i in range(18):
     if i == 0 or i == 5 or i == 6 or i == 10 or i == 11 or i == 12 or i == 15:
        painter.pencolor("#E67F17")
     else: painter.pencolor("orange")
     painter.penup()
     painter.goto(xcor[i], ycor[i])
     painter.setheading(angle)
     painter.pendown()
     painter.pensize(5)
     painter.circle(25, -100)
     painter.right(160)
     painter.circle(25, -100)
     angle = angle + 1
   

# Set up coordinated for bats
xcor = [-450, -270, -150, 0, -300, 400, 350, -225, -175, -125, 325, 375, 325, -10, 300, -110, -470, 290]
ycor = [50, 75, 200, 125, 150, 175, 250, 25, 50, 400, 300, 125, 250, 0, 25, 50, 250, 100]

direction = -90
thickness = 2

# Draw bats
for i in range(18):
    painter.penup()
    painter.goto(xcor[i], ycor[i])
    painter.setheading(direction)
    painter.pendown()
    painter.pensize(thickness)
    painter.pencolor("black")
    painter.circle(25, -150)
    painter.right(180)
    painter.circle(25, -150)
    direction = direction - 2
    thickness = thickness + 0.1


Robot = trtl.Turtle()
Robot.hideturtle()
Robot.color("white")
Robot.penup()
Robot.goto(-400,300)
Robot.showturtle()
Robot.shape("ezgif-8a7a5373270cb075.gif")
Robot.shapesize(5)
Robot.speed(1)
Robot.goto(-500,300)
Robot.forward(10000)



wn.mainloop()