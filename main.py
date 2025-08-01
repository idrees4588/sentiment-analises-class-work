import tkinter as tk
import random

# Game configuration
WIDTH = 400
HEIGHT = 400
SEG_SIZE = 20
UPDATE_DELAY = 100  # ms

class SnakeGame:
    def __init__(self, master):
        self.master = master
        self.master.title('Simple Snake Game')
        self.canvas = tk.Canvas(master, width=WIDTH, height=HEIGHT, bg='black')
        self.canvas.pack()
        self.direction = 'Right'
        self.running = True
        self.snake = [(SEG_SIZE * 2, SEG_SIZE * 2), (SEG_SIZE, SEG_SIZE * 2), (0, SEG_SIZE * 2)]
        self.food = self.place_food()
        self.score = 0
        self.hack_wall = False  # Hack flag
        self.master.bind('<Key>', self.on_key_press)
        self.update()

    def place_food(self):
        while True:
            x = random.randint(0, (WIDTH - SEG_SIZE) // SEG_SIZE) * SEG_SIZE
            y = random.randint(0, (HEIGHT - SEG_SIZE) // SEG_SIZE) * SEG_SIZE
            if (x, y) not in self.snake:
                return (x, y)

    def on_key_press(self, event):
        key = event.keysym
        opposites = {'Up': 'Down', 'Down': 'Up', 'Left': 'Right', 'Right': 'Left'}
        if key in opposites and opposites[key] != self.direction:
            self.direction = key
        elif key == 'space':
            self.hack_wall = True  # Now enables permanent wall hack

    def move_snake(self):
        head_x, head_y = self.snake[0]
        if self.direction == 'Up':
            new_head = (head_x, head_y - SEG_SIZE)
        elif self.direction == 'Down':
            new_head = (head_x, head_y + SEG_SIZE)
        elif self.direction == 'Left':
            new_head = (head_x - SEG_SIZE, head_y)
        else:
            new_head = (head_x + SEG_SIZE, head_y)
        self.snake = [new_head] + self.snake[:-1]

    def grow_snake(self):
        self.snake.append(self.snake[-1])

    def check_collisions(self):
        head = self.snake[0]
        # Wall collision
        if not (0 <= head[0] < WIDTH and 0 <= head[1] < HEIGHT):
            if self.hack_wall:
                # Permanent hack: always wrap
                x, y = head
                x = x % WIDTH
                y = y % HEIGHT
                self.snake[0] = (x, y)
                return False
            return True
        # Self collision
        if head in self.snake[1:]:
            return True
        return False

    def update(self):
        if not self.running:
            return
        self.move_snake()
        if self.snake[0] == self.food:
            self.grow_snake()
            self.food = self.place_food()
            self.score += 1
        if self.check_collisions():
            self.running = False
            self.canvas.create_text(WIDTH//2, HEIGHT//2, fill='red', font=('Arial', 24), text='Game Over!')
            self.canvas.create_text(WIDTH//2, HEIGHT//2+30, fill='white', font=('Arial', 14), text=f'Score: {self.score}')
            return
        self.draw()
        self.master.after(UPDATE_DELAY, self.update)

    def draw(self):
        self.canvas.delete('all')
        # Draw snake
        for x, y in self.snake:
            self.canvas.create_rectangle(x, y, x+SEG_SIZE, y+SEG_SIZE, fill='green')
        # Draw food
        fx, fy = self.food
        self.canvas.create_oval(fx, fy, fx+SEG_SIZE, fy+SEG_SIZE, fill='red')
        # Draw score
        self.canvas.create_text(40, 10, fill='white', font=('Arial', 12), text=f'Score: {self.score}')

if __name__ == '__main__':
    root = tk.Tk()
    game = SnakeGame(root)
    root.mainloop()
