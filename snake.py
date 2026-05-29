from turtle import Turtle

START_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]

MOVE_DISTANCE = 20

UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:

    def __init__(self):

        self.segments = []

        self.create_snake()

        self.head = self.segments[0]

        # Professional Snake Head
        self.head.shape("square")
        self.head.color("#006400")  # Dark Green
        self.head.shapesize(stretch_wid=1.2, stretch_len=1.2)

    def create_snake(self):

        for position in START_POSITIONS:
            self.add_segment(position)

    def add_segment(self, position):

        new_segment = Turtle()

        # Classic Snake Body
        new_segment.shape("square")

        # Body Color
        new_segment.color("#32CD32")  # Lime Green

        # Slightly Smaller Than Head
        new_segment.shapesize(stretch_wid=0.9, stretch_len=0.9)

        new_segment.penup()

        new_segment.goto(position)

        self.segments.append(new_segment)

    def extend(self):

        self.add_segment(self.segments[-1].position())

    def move(self):

        for seg_num in range(len(self.segments) - 1, 0, -1):

            new_x = self.segments[seg_num - 1].xcor()

            new_y = self.segments[seg_num - 1].ycor()

            self.segments[seg_num].goto(new_x, new_y)

        self.head.forward(MOVE_DISTANCE)

    def up(self):

        if self.head.heading() != DOWN:

            self.head.setheading(UP)

    def down(self):

        if self.head.heading() != UP:

            self.head.setheading(DOWN)

    def left(self):

        if self.head.heading() != RIGHT:

            self.head.setheading(LEFT)

    def right(self):

        if self.head.heading() != LEFT:

            self.head.setheading(RIGHT)

    def reset(self):

        for segment in self.segments:

            segment.goto(1000, 1000)

        self.segments.clear()

        self.create_snake()

        self.head = self.segments[0]

        # Reset Head Style
        self.head.shape("square")
        self.head.color("#006400")
        self.head.shapesize(stretch_wid=1.2, stretch_len=1.2)