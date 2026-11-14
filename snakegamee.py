print ("hello")
import turtle
import random
paper=turtle.Screen()
paper.setup(500,500)
snake=turtle.Turtle()
food=turtle.Turtle()
pen=turtle.Turtle()
pen.up()
pen.down()
pen.fillcolor("lightgreen")
pen.begin_fill()
for i in range(4):
    pen.forward(500)
    pen.right(90)
pen.end_fill()
pen.up()
pen.goto(0,0)
pen.down()
food.shape("circle")
snake.shape("square")
snake.color("red")
food.color("yellow")
snake.up()
snake.goto(250,-250)
xcoordinate=random.randint(0,500)
ycoordinate=random.randint(-500,0)
food.up()
food.goto(xcoordinate,ycoordinate)
snake.direction="start"
def up():
    snake.direction="up"
def down():
    snake.direction="down"
def left():
    snake.direction="left"
def right():
    snake.direction="right"
def move():
    if snake.direction == "up":
        y=snake.ycor()
        snake.sety(y+2)
    elif snake.direction == "down":
        y=snake.ycor()
        snake.sety(y-2)
    elif snake.direction == "left":
        x=snake.xcor()
        snake.setx(x-2)
    elif snake.direction == "right":
        x=snake.xcor()
        snake.setx(x+2)
paper.listen()
paper.onkey(up,"w")
paper.onkey(down,"s")
paper.onkey(left,"a")
paper.onkey(right,"d")
snake.up()
score=0
while True:
    if snake.xcor() > 500 or snake.ycor() > 0 or snake.xcor() < 0 or snake.ycor() < -500:
       pen.clear()
       pen.write("game over", font=("arial",30,"bold"))
       break 
    elif snake.distance(food) < 20:
        xcoordinate2=random.randint(0,500)
        ycoordinate2=random.randint(-500,0)
        food.goto(xcoordinate2,ycoordinate2)
        pen.clear()
        score = score + 1
        pen.write(score, font=("arial", 30, "bold"))
    paper.update()
    move()
    print(snake.xcor(),snake.ycor())
turtle.mainloop()
    