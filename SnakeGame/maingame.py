from snake import Snake
from turtle import Screen
from food import Food
from scoreboard import Scoreboard
import time


window = Screen()
window.title("Snake Game")
window.setup(width=600, height=600)
window.bgcolor("black")   
window.getcanvas().winfo_toplevel().iconbitmap(default=r"c:\Users\disfra\OneDrive\python x\SnakeGame\Snakelogo.ico")





def restart():
    window.clear()
    window.bgcolor("black")
    game()


def game():
    window.tracer(0)
    jake = Snake()
    score = Scoreboard()
    jake_food = Food()
    window.listen()
    window.onkey(jake.up,"Up")
    window.onkey(jake.r,"Right")
    window.onkey(jake.l,"Left")
    window.onkey(jake.down,"Down")
    window.onkey(restart,"r")


    game_on = True
    while game_on :
        window.update()
        time.sleep(0.1)
        jake.move()
        
        if jake.head.distance(jake_food) < 15 :
            jake_food.appear()
            jake.extend()
            score.increase_score()

        if jake.head.xcor() > 275 or jake.head.ycor() > 275 or jake.head.xcor() < -275 or jake.head.ycor() < -275 :
            score.game_over()
            jake.snake_clear()
            jake_food.hideturtle()
            window.update()
            game_on = False
              

        for part in jake.turtles[:-3]:
            if jake.head.distance(part) < 10:
                score.game_over()
                jake.snake_clear()
                jake_food.hideturtle()
                window.update()
                game_on = False


game()
    
window.mainloop()