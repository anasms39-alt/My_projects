from turtle import Turtle
class Snake :
    def __init__(self):
        self.turtles = []
        self.homepositions = [(-40,0),(-20,0),(0,0)]
        self.create_snake()
        self.head = self.turtles[-1]
        self.tail = self.turtles[0]

    def create_snake(self):
        for i in range(len(self.homepositions)) :
            new_turtle = Turtle("square")
            new_turtle.color("gold")
            new_turtle.penup()
            new_turtle.goto(self.homepositions[i])
            self.turtles.append(new_turtle)

    def move(self):
        for i in range(len(self.turtles)-1):
            self.turtles[i].goto(self.turtles[i+1].pos()) 
        self.head.forward(20)

    def up(self):
        self.head.setheading(90)    

    def down(self):
        self.head.setheading(270)

    def r(self):
        self.head.setheading(0)                  
        
    def l(self):
        self.head.setheading(180)  

    def extend(self):
        new_part = Turtle("square")
        new_part.color("gold")
        new_part.penup()
        new_part.goto(self.tail.pos())
        self.turtles.insert(0,new_part)
    
    def snake_clear(self):
        for turtle in self.turtles:
            turtle.hideturtle()
