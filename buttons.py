from turtle import Turtle

class Button(Turtle):

    def __init__(self, text, x, y, color="darkgreen"):

        super().__init__()

        self.hideturtle()

        self.penup()

        self.x = x
        self.y = y

        self.width = 260
        self.height = 70

        self.button_color = color

        self.draw_button(text)

    def draw_button(self, text):

        self.goto(self.x, self.y)

        self.color("white", self.button_color)

        self.begin_fill()

        for _ in range(2):

            self.forward(self.width)

            self.right(90)

            self.forward(self.height)

            self.right(90)

        self.end_fill()

        # Center Text Properly
        self.goto(self.x + self.width / 2, self.y - 48)

        self.color("white")

        self.write(
            text,
            align="center",
            font=("Arial", 20, "bold")
        )

    def is_clicked(self, x, y):

        return (
            self.x <= x <= self.x + self.width and
            self.y - self.height <= y <= self.y
        )