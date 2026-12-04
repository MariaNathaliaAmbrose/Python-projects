from turtle import Turtle
Startpos=(0,-280)
movdis=10
finishline_y=280

class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.go_to_start()
        self.setheading(90)

    def go_up(self):
        self.forward(movdis)
    def go_to_start(self):
        self.goto(Startpos)
    def is_at_finline(self):
        if self.ycor() > finishline_y:
            return True
        else:
            return False