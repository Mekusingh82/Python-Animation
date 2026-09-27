import tkinter as tk
import time

# Set up the window and canvas
window = tk.Tk()
window.title("Bouncing Ball Animation")
canvas = tk.Canvas(window, width=400, height=300, bg="white")
canvas.pack()

# Create a ball shape
ball = canvas.create_oval(10, 10, 50, 50, fill="blue")

# Set the movement speed (velocity)
x_speed = 3
y_speed = 2

# Main animation loop
while True:
    canvas.move(ball, x_speed, y_speed)
    pos = canvas.coords(ball)

    # Bounce off the walls
    if pos[2] >= 400 or pos[0] <= 0:
        x_speed = -x_speed
    if pos[3] >= 300 or pos[1] <= 0:
        y_speed = -y_speed

    window.update()
    time.sleep(0.02) # Controls the frame rate
