import random
import tkinter as tk

# Canvas aur Window Window Setup 
root = tk.Tk()
root.title("Rainbow Bounce - Built-in Python Game")
root.geometry("500x400")
root.resizable(False, False)

canvas = tk.Canvas(root, width=500, height=400, bg="#11111b", highlightthickness=0)
canvas.pack()

# Initial State  
ball_color = ["#ff0055", "#00ffcc", "#9900ff", "#00ff66"]
dx, dy = 4, -4
paddle_x = 200

# Draw Game Elements
ball = canvas.create_oval(
    235, 185, 265, 215, fill=random.choice(ball_color), outline=""
)                                   
paddle = canvas.create_rectangle(
    paddle_x, 370, paddle_x + 90, 380, fill="#00e5ff", outline=""
)

# Controls (Keyboard Controls)
def move_left(event):
    global paddle_x
    if paddle_x > 0:
        paddle_x -= 20
        canvas.moveto(paddle, paddle_x, 370)
    
def move_right(event):
    global paddle_x
    if paddle_x < 410:
        paddle_x += 20
        canvas.moveto(paddle, paddle_x, 370)

root.bind("<Left>", move_left)
root.bind("<Right>", move_right)

# Game Animation Loop
def update():
    global dx, dy

    # Ball ki pos read karna
    pos = canvas.coords(ball)

    # Wall Collisions & Color Change
    if pos[0] <= 0 or pos[2] >= 500:
        dx *= -1
        canvas.itemconfig(ball, fill=random.choice(ball_color))

    # Paddle Collision Check
    if pos[3] >= 370 and pos[1] < 375:
        if pos[2] >= paddle_x and pos[0] <= paddle_x + 90:
            dy *= -1
            canvas.itemconfig(ball, fill=random.choice(ball_color))

    # Reset if ball misses paddle
    if pos[3] >= 400:
        canvas.coords(ball, 235, 185, 265, 215)
        dy = -4
    
    # Move Ball
    canvas.move(ball, dx, dy)

    # Frame Loop (~60 FPS)
    root.after(16, update)


# Start Game
update()
root.mainloop()