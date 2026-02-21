import turtle
import time
import random

# ================= SETTINGS =================
STEP = 20
WIDTH = 600
HEIGHT = 600
START_DELAY = 0.1
HUMAN_RANDOMNESS = 0.1   # 0 = perfekt | 0.2 = menschlicher
# ============================================

score = 0
highscore = 0
delay = START_DELAY

wn = turtle.Screen()
wn.setup(WIDTH, HEIGHT)
wn.bgcolor("black")
wn.title("Snake Natural AI")
wn.tracer(0)

head = turtle.Turtle()
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "right"

food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(100, 0)

pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)

segments = []

# ---------------- MOVE ----------------
def move():
    if head.direction == "up":
        head.sety(head.ycor() + STEP)
    elif head.direction == "down":
        head.sety(head.ycor() - STEP)
    elif head.direction == "left":
        head.setx(head.xcor() - STEP)
    elif head.direction == "right":
        head.setx(head.xcor() + STEP)

# ---------------- SMART NATURAL AI ----------------
def ai():
    directions = ["up", "down", "left", "right"]
    possible_moves = []

    for direction in directions:
        x = head.xcor()
        y = head.ycor()

        if direction == "up":
            y += STEP
        elif direction == "down":
            y -= STEP
        elif direction == "left":
            x -= STEP
        elif direction == "right":
            x += STEP

        # Wand vermeiden
        if abs(x) > WIDTH/2 - STEP or abs(y) > HEIGHT/2 - STEP:
            continue

        # Körper vermeiden
        blocked = False
        for seg in segments:
            if seg.distance(x, y) < 15:
                blocked = True
                break
        if blocked:
            continue

        # Bewertung: Manhattan-Distanz
        distance = abs(food.xcor() - x) + abs(food.ycor() - y)
        possible_moves.append((direction, distance))

    if not possible_moves:
        return

    # Sortieren nach bester Distanz
    possible_moves.sort(key=lambda m: m[1])

    # Menschliche Zufälligkeit
    if random.random() < HUMAN_RANDOMNESS and len(possible_moves) > 1:
        head.direction = possible_moves[1][0]
    else:
        head.direction = possible_moves[0][0]

# ---------------- RESET ----------------
def reset():
    global score, delay
    time.sleep(0.8)

    head.goto(0, 0)
    head.direction = "right"

    for seg in segments:
        seg.goto(1000, 1000)

    segments.clear()
    score = 0
    delay = START_DELAY

# ---------------- GAME LOOP ----------------
while True:
    wn.update()

    ai()

    # Körper bewegen
    for i in range(len(segments)-1, 0, -1):
        segments[i].goto(segments[i-1].xcor(),
                         segments[i-1].ycor())

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # Wand-Kollision
    if abs(head.xcor()) > WIDTH/2 - STEP or abs(head.ycor()) > HEIGHT/2 - STEP:
        reset()

    # Selbst-Kollision
    for seg in segments:
        if seg.distance(head) < 15:
            reset()

    # Essen
    if head.distance(food) < 15:
        x = random.randrange(-280, 280, STEP)
        y = random.randrange(-280, 280, STEP)
        food.goto(x, y)

        new_seg = turtle.Turtle()
        new_seg.shape("square")
        new_seg.color("grey")
        new_seg.penup()
        segments.append(new_seg)

        score += 10
        if score > highscore:
            highscore = score

        delay *= 0.97

    # Anzeige
    pen.clear()
    pen.write(f"Score: {score}   Highscore: {highscore}",
              align="center",
              font=("Courier", 24, "normal"))

    time.sleep(delay)

wn.mainloop()