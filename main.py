from turtle import Screen, Turtle
from snake import Snake
from food import Food
from scoreboard import Scorecard
from buttons import Button
from levels import LEVELS
import time
import pygame

# ---------------- SOUND SETUP ---------------- #

pygame.mixer.init()

eat_sound = pygame.mixer.Sound("dist/assets/sounds/eat.mp3")
gameover_sound = pygame.mixer.Sound("dist/assets/sounds/game_over.mp3")
levelup_sound = pygame.mixer.Sound("dist/assets/sounds/levelup.mp3")
win_sound = pygame.mixer.Sound("dist/assets/sounds/win.mp3")
start_sound = pygame.mixer.Sound("dist/assets/sounds/start.mp3")

# ---------------- SCREEN SETUP ---------------- #

screen = Screen()

screen.setup(width=750, height=750)

screen.bgcolor("black")

screen.title("Professional Snake Game")

screen.tracer(0)

# ---------------- BORDER ---------------- #

border = Turtle()

border.hideturtle()

border.color("white")

border.penup()

border.goto(-320, -300)

border.pendown()

border.pensize(4)

for _ in range(4):

    border.forward(640)

    border.left(90)

# ---------------- GAME OBJECTS ---------------- #

snake = Snake()

# HIDE SNAKE AT START
for segment in snake.segments:
    segment.hideturtle()

food = Food()

food.hideturtle()

scoreboard = Scorecard()

# ---------------- GAME VARIABLES ---------------- #

game_started = False

game_over = False

current_level = 1

foods_eaten = 0

# ---------------- BUTTONS ---------------- #

start_button = Button("START GAME", -130, 40)

restart_button = None

end_button = None

# ---------------- RESTART GAME ---------------- #

def restart_game():

    global game_over
    global current_level
    global foods_eaten
    global game_started

    snake.reset()

    # SHOW SNAKE AGAIN
    for segment in snake.segments:
        segment.showturtle()

    scoreboard.clear()

    scoreboard.reset()

    current_level = 1

    foods_eaten = 0

    game_over = False

    food.refresh()

    food.showturtle()

    if restart_button:
        restart_button.clear()

    if end_button:
        end_button.clear()

# ---------------- HANDLE CLICK ---------------- #

def handle_click(x, y):

    global game_started

    # START SCREEN
    if not game_started:

        if start_button.is_clicked(x, y):

            start_sound.play()

            start_button.clear()

            screen.update()

            # 5 SECOND DELAY
            time.sleep(3)

            # SHOW SNAKE
            for segment in snake.segments:
                segment.showturtle()

            # SHOW FOOD
            food.showturtle()

            game_started = True

    # GAME OVER BUTTONS
    else:

        if game_over:

            if restart_button and restart_button.is_clicked(x, y):

                restart_game()

            elif end_button and end_button.is_clicked(x, y):

                screen.bye()

# ---------------- CLICK EVENT ---------------- #

screen.onclick(handle_click)

# ---------------- KEYBOARD CONTROLS ---------------- #

screen.listen()

screen.onkey(snake.up, "Up")

screen.onkey(snake.down, "Down")

screen.onkey(snake.left, "Left")

screen.onkey(snake.right, "Right")

# ---------------- MAIN LOOP ---------------- #

while True:

    screen.update()

    if game_started and not game_over:

        time.sleep(LEVELS[current_level]["speed"])

        snake.move()

        # ---------------- FOOD COLLISION ---------------- #

        if snake.head.distance(food) < 15:

            eat_sound.play()

            food.refresh()

            snake.extend()

            scoreboard.increase_score()

            foods_eaten += 1

            # ---------------- NEXT LEVEL ---------------- #

            if foods_eaten >= LEVELS[current_level]["target"]:

                if current_level < 5:

                    levelup_sound.play()

                    current_level += 1

                    scoreboard.next_level()

                    foods_eaten = 0

                else:

                    win_sound.play()

                    scoreboard.win_game()

                    game_over = True

        # ---------------- WALL COLLISION ---------------- #

        if (
            snake.head.xcor() > 300 or
            snake.head.xcor() < -300 or
            snake.head.ycor() > 300 or
            snake.head.ycor() < -300
        ):

            gameover_sound.play()

            scoreboard.game_over()

            game_over = True

        # ---------------- TAIL COLLISION ---------------- #

        for segment in snake.segments[1:]:

            if snake.head.distance(segment) < 10:

                gameover_sound.play()

                scoreboard.game_over()

                game_over = True

        # ---------------- SHOW BUTTONS ---------------- #

        if game_over:

            restart_button = Button(
                "RESTART GAME",
                -130,
                -120,
                "blue"
            )

            end_button = Button(
                "EXIT GAME",
                -130,
                -220,
                "red"
            )

# ---------------- EXIT ---------------- #

screen.exitonclick()