import tkinter as tk
import random

# --- Game Settings ---
GAME_WIDTH = 600
GAME_HEIGHT = 600
SPEED = 120        # Lower is faster
SPACE_SIZE = 25    # Size of the snake body parts and food
BODY_PARTS = 3     # Starting length of the snake
SNAKE_COLOR = "#00FF00" # Green
FOOD_COLOR = "#FF0000"  # Red
BACKGROUND_COLOR = "#000000" # Black

class Snake:
    def __init__(self):
        self.body_size = BODY_PARTS
        self.coordinates = []
        self.squares = []

        # Create the initial coordinates for the snake
        for i in range(0, BODY_PARTS):
            self.coordinates.append([0, 0])

        # Draw the snake on the canvas
        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag="snake")
            self.squares.append(square)

class Food:
    def __init__(self):
        # Generate random coordinates aligned with the grid
        x = random.randint(0, int(GAME_WIDTH / SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, int(GAME_HEIGHT / SPACE_SIZE) - 1) * SPACE_SIZE
        self.coordinates = [x, y]
        
        # Draw the food on the canvas
        canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food")

def next_turn(snake, food):
    # Unpack the coordinates of the head
    x, y = snake.coordinates[0]

    # Calculate the new position based on the current direction
    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    # Insert the new head coordinates
    snake.coordinates.insert(0, (x, y))

    # Draw the new head
    square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)
    snake.squares.insert(0, square)

    # Check if the snake ate the food
    if x == food.coordinates[0] and y == food.coordinates[1]:
        global score
        score += 1
        label.config(text="Score: {}".format(score))
        canvas.delete("food")
        food = Food() # Spawn new food
    else:
        # If no food was eaten, remove the last segment of the tail
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    # Check for game over conditions
    if check_collisions(snake):
        game_over()
    else:
        # Schedule the next turn
        window.after(SPEED, next_turn, snake, food)

def change_direction(new_direction):
    global direction
    # Prevent the snake from reversing directly into itself
    if new_direction == 'left' and direction != 'right':
        direction = new_direction
    elif new_direction == 'right' and direction != 'left':
        direction = new_direction
    elif new_direction == 'up' and direction != 'down':
        direction = new_direction
    elif new_direction == 'down' and direction != 'up':
        direction = new_direction

def check_collisions(snake):
    x, y = snake.coordinates[0]

    # Check wall collisions
    if x < 0 or x >= GAME_WIDTH:
        return True
    elif y < 0 or y >= GAME_HEIGHT:
        return True

    # Check self collisions
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True

    return False

def game_over():
    # Clear the board and display the Game Over text
    canvas.delete(tk.ALL)
    canvas.create_text(
        canvas.winfo_width()/2, 
        canvas.winfo_height()/2, 
        font=('Arial', 50, 'bold'), 
        text="GAME OVER", 
        fill="red", 
        tag="gameover"
    )

# --- Main Window Setup ---
window = tk.Tk()
window.title("Snake Game")
window.resizable(False, False)

# Initialize global game state
score = 0
direction = 'down'

# Create the Score Label
label = tk.Label(window, text="Score: {}".format(score), font=('Arial', 30))
label.pack()

# Create the Game Canvas
canvas = tk.Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

# Update window layout to center it on the screen (optional, but nice)
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = int((screen_width/2) - (window_width/2))
y = int((screen_height/2) - (window_height/2))
window.geometry(f"{window_width}x{window_height}+{x}+{y}")

# Bind keyboard arrow keys to the change_direction function
window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))

# Initialize the game objects and start the loop
snake = Snake()
food = Food()
next_turn(snake, food)

# Start the Tkinter event loop
window.mainloop()
