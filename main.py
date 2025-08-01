import turtle
import time
import random
delay = 0.1

score =0
high_score = 0 


# set up screen
w = turtle.Screen()
w.title("snake game by DUCCT")
w.bgcolor("green")
w.setup(width=600, height=600)
w.tracer(0) #turn off screen update
#snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.penup()
head.goto(0,0)
head.direction = "up"

#snake food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,0)


segments = []

# pen

pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("Score: 0 High Score: 0", align="center", font=("Courier", 24, "normal"))

#Funtions
def go_ups():
    if head.direction != "down":
        head.direction = "up"
def go_downs():
    if head.direction != "up":
        head.direction = "down"
def go_lefts():
    if head.direction != "right":
        head.direction = "left"
def go_rights():
    if head.direction != "left":
        head.direction = "right"


def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()

        head.setx(x + 20)
# Keyboard bindings
w.listen()
w.onkeypress(go_ups, "w")
w.onkeypress(go_downs, "s")
w.onkeypress(go_lefts, "a")
w.onkeypress(go_rights, "d")
#main loop\


while True:
    w.update()
    #check for a collision with the food
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290 :
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"

        for segment in segments:
            segment.goto(1000,1000)
        
        score = 0
        pen.clear()
        pen.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
        #CLEAR list
        segments.clear()
    if head.distance(food) < 20:
        x = random.randint(-300, 300)
        y = random.randint(-300, 300)
        food.goto(x, y)
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)

        score +=10
        if score> high_score:
            high_score = score

        pen.clear()
        pen.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    # move the end segment 1st in row
    for index in range(len(segments)-1,0,-1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)

    # move segment 0 to where the head is
    if len(segments)>0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)


    move()

    #check for head colision
    for segment in segments:
        if segment.distance(head) <20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"
            
            
    # hide the segment
            for segment in segments:
                segment.goto(1000,1000)

            segments.clear()
    time.sleep(delay)


w.mainloop()