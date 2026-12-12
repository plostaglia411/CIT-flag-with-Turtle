

import turtle

#--- setup ---
screen = turtle.Screen()
screen.setup(900, 600)
screen.title("American Flag")
screen.bgcolor("black")
screen.tracer(1) # 0 draw instantly 1 for each line; call update() at the end

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# --- offically scaled ---
FLAG_H = 400             # flag height
FLAG_W = FLAG_H * 1.9    # flag width (1.9 ratio)
STRIPE_H = FLAG_H / 13   # each stripe height
CANTON_W = FLAG_W * 0.4  # blue field width
CANTON_H = STRIPE_H * 7  # blue field height (7 stripes)

#RED = "#B22234"
#BLUE = "#3C3B6E"
#WHITE = "#FFFFFF"

RED = "#FF0000"
BLUE = "#0000FF"
WHITE = "#FFFFFF"
# Light Blue / Sky Blue: #87CEE
# Deep Sky Blue: #00BFFF
# Royal Blue: #4169E1
# Electric Blue: #7DF9FF

# Top-left corner of the flag
left = -FLAG_W / 2
top = FLAG_H / 2
#print("American Flag by Patrick L")

def rect(x, y, w, h, color):
    """Draw a filled rectangle with top-left corner at (x, y)."""
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.color(color)
    t.begin_fill()
    t.pendown()
    for side in (w, h, w, h):
        t.forward(side)
        t.right(90)
    t.end_fill()
    t.penup()


def star(cx, cy, size, color):
    """Draw a 5-pointed star centered at (cx, cy) with outer radius `size`."""
    # Start at the top point and draw the star using 144-degree turns
    side = size * 1.1756  # side length of a pentagram for a given circumradius
    t.penup()
    t.goto(cx - side / 2, cy + size * 0.3633 - size * 0.3633 - size * 0.809)
    t.goto(cx - side / 2, cy - size * 0.809)
    t.setheading(36)
    t.color(color)
    t.begin_fill()
    t.pendown()
    for _ in range(5):
        t.forward(side * 1.618)
        t.right(144)
    t.end_fill()
    t.penup()

# --- Draw the 13 stripes ---
for i in range(13):
    color = RED if i % 2 == 0 else WHITE
    rect(left, top - i * STRIPE_H, FLAG_W, STRIPE_H, color)

# --- Draw the blue canton ---
rect(left, top, CANTON_W, CANTON_H, BLUE)

# --- Draw the 50 stars (9 rows alternating 6 and 5 stars) ---
col_gap = CANTON_W / 12   # horizontal spacing unit
row_gap = CANTON_H / 10   # vertical spacing unit
star_size = STRIPE_H * 0.8 * 0.5 * 1.0  # outer radius

for row in range(9):
    y = top - row_gap * (row + 1)
    if row % 2 == 0:
        # 6 stars
        for col in range(6):
            x = left + col_gap * (2 * col + 1)
            star(x, y, star_size, WHITE)
    else:
        # 5 stars
        for col in range(5):
            x = left + col_gap * (2 * col + 2)
            star(x, y, star_size, WHITE)

screen.update()
screen.mainloop()

'''
American flag with the correct proportions 
(based on the official 1.9:1 ratio), 13 stripes, 
and 50 stars in the official 9-row staggered pattern.

How it works:
rect() draws filled rectangles, used for both the 13 alternating red/white stripes and the blue canton.
star() draws a 5-pointed star using the classic 144° turn technique.
The stars follow the official layout: 9 rows alternating between 6 and 5 stars (5×6 + 4×5 = 50).
Proportions follow the official spec: the canton is 40% of the flag’s width and spans the top 7 stripes.

Change FLAG_H to make the flag bigger or smaller.
Remove screen.tracer(0) and screen.update() if you’d like to watch it being drawn.
Adjust star_size if you want larger or smaller stars.
'''
