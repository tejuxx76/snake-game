from turtle import Turtle

ALIGNMENT = "center"

FONT = ("Courier", 20, "bold")


class Scorecard(Turtle):

    def __init__(self):

        super().__init__()

        self.score = 0

        self.level = 1

        self.color("white")

        self.penup()

        self.hideturtle()

        self.update_scoreboard()

    def update_scoreboard(self):

        self.clear()

        # ALWAYS FIX POSITION
        self.goto(0, 340)

        self.write(
            f"Score : {self.score}      |      Level : {self.level}",
            align=ALIGNMENT,
            font=FONT
        )

    def increase_score(self):

        self.score += 1

        self.update_scoreboard()

    def next_level(self):

        self.level += 1

        self.update_scoreboard()

    def reset(self):

        self.score = 0

        self.level = 1

        self.update_scoreboard()

    def game_over(self):

        self.goto(0, 50)

        self.write(
            "💀 YOU LOST",
            align=ALIGNMENT,
            font=("Arial", 30, "bold")
        )

        self.goto(0, 10)

        self.write(
            "Better Luck Next Time",
            align=ALIGNMENT,
            font=("Arial", 18, "normal")
        )

    def win_game(self):

        self.goto(0, 50)

        self.write(
            "🏆 CONGRATULATIONS",
            align=ALIGNMENT,
            font=("Arial", 30, "bold")
        )

        self.goto(0, 10)

        self.write(
            "You Completed All Levels!",
            align=ALIGNMENT,
            font=("Arial", 18, "normal")
        )