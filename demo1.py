import turtle
import colorsys

# 1. Setup the window screen
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.bgcolor("black")
screen.title("Live Rotating Rainbow")

# 2. Setup the turtle painter
t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# Turn off automatic screen updates for smooth, high-speed rendering
turtle.tracer(0, 0)

# Initial rotation angle tracking
current_rotation = 0

# 3. Main Animation Loop
while True:
    t.clear()  # Clear the previous frame
    
    # Draw the geometric pattern
    for i in range(120):
        # Generate a shifting color from the rainbow spectrum
        hue = i / 120
        rgb = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
        t.pencolor(rgb)
        
        # Position and rotate the turtle for the current frame
        t.up()
        t.goto(0, 0)
        t.down()
        
        # Set heading based on the base pattern angle + the active global rotation
        t.setheading(i * 3 + current_rotation)
        
        # Draw a petal line
        t.forward(100)
        t.left(60)
        t.forward(50)
        t.right(120)
        t.forward(50)

    # Update the screen to show the completed frame
    turtle.update()
    
    # Advance the rotation angle for the next frame (increase for faster spin)
    current_rotation += 1

# Keeps the script active (though the while loop runs indefinitely until closed)
turtle.done()
