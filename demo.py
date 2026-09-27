import turtle
import colorsys

# 1. Screen Configuration
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colorful Rotating Spiral")

# 2. Turtle Configuration
t = turtle.Turtle()
t.speed(0)          # 0 is the fastest speed possible
turtle.tracer(0, 0) # Instantly draws frames for seamless, lag-free rotation

# 3. Draw the colorful pattern
# We use standard HSL (Hue, Saturation, Lightness) color spacing
num_lines = 400
for i in range(num_lines):
    # Dynamically shift through the full color spectrum (rainbow)
    hue = i / num_lines
    rgb = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
    t.pencolor(rgb)
    
    # Draw forward and rotate slightly to create the spiral effect
    t.forward(i * 1.5)
    t.left(59)         # Change this angle (e.g., 61, 89, 121) for completely new shapes

# 4. Refresh and keep the window open
turtle.update()
turtle.done()
