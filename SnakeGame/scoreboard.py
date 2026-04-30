from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.highscore = self.get_higherscore()
        self.color("white")
        self.penup()
        self.goto(0,250)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"Score: {self.score}   High score: {self.highscore}",align="center",font=("Arial","20","normal"))    

    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

    def get_higherscore(self):
        with open("logs.txt", "r") as file :
            file.seek(10) 
            return int(file.read()) 

    def save_higherscore(self):
        with open("logs.txt","w") as file :
            file.seek(10)
            file.write(f"{self.highscore}")


    def game_over(self):
        self.screen.bgcolor("darkred")
        self.clear()
        self.goto(0,0)
        if self.score > self.highscore:
            self.highscore = self.score
            self.save_higherscore()
        self.write(f"\n\n------------- Game Over! -------------\n\nFinal Score: {self.score}\n\nHigh Score: {self.highscore}\n\n\nClick anywhere to exit or Click R to reset",align="center",font=("Comic Sans MS",20,"normal"))        