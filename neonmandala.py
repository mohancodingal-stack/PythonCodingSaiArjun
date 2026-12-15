import turtle
s=turtle.Screen()
s.bgcolor("black")
s.title("Neon Mandala")
board=turtle.Turtle()
board.speed("fastest")
board.hideturtle()
colors = ["red", "orange", "yellow", "lime", "cyan", "violet", "pink", "white"]
for i in range(10000):
    board.forward(i*2)
    board.right(91)
    board.color(colors[i % len(colors)])
turtle.done()
"""

4) Draw the outer colour spiral.
   a) Create a list of neon colours.
   b) Use a loop to repeat the drawing 80 times.
   c) Cycle through colours using the remainder operator `%`.
   d) Move forward by an increasing distance.
   e) Turn right by 91 degrees to create a spiral effect.

5) Move to the centre and draw a filled star.
   a) Lift the pen using `penup()`.
   b) Move to the starting position using `goto()`.
   c) Set the turtle direction using `setheading()`.
   d) Put the pen down using `pendown()`.
   e) Use `begin_fill()` and `end_fill()` to colour the star.
   f) Use a loop to draw a 5-point star.

6) Draw the inner petal ring.
   a) Move the turtle back to the centre.
   b) Create a list of petal colours.
   c) Use an outer loop to draw 36 petals.
   d) Use an inner loop to draw one square petal.
   e) Fill each petal with colour.
   f) Turn slightly after each petal to create a circular pattern.

7) Keep the drawing window open.
   a) Use `turtle.done()` to display the completed mandala.
"""