import tkinter as tk #importing toolkit interface
import time

root = tk.Tk() # Creates main window of application
root.title("Moving Dot") # Set title of the window

# Creating a Canvas widget
canvas = tk.Canvas(root, width=400, height=300, bg="white") #put Canvas in main window, with dimensions and colour
canvas.pack() #pack() function handles layout in window

# Creating a dot (My first "robot") Silent Island - Equator Full EP
dot = canvas.create_oval(50, 50, 20, 20, fill="blue")

# Movement function
def move_right(obj, distance):
    canvas.move(obj, distance, 0) # move x pixels right, 0 pixels down
    root.update()
    time.sleep(0.001) # animation

def move_down(obj, distance):
    canvas.move(obj, 0, distance)
    root.update()
    time.sleep(0.001)

def move_left(obj, distance):
    canvas.move(obj, - distance, 0)
    root.update()
    time.sleep(0.001)

def move_up(obj, distance):
    canvas.move(obj, 0, - distance)
    root.update()
    time.sleep(0.001)

# Main loop
try:
    while True:
        for i in range(150):
            move_right(dot, 2) # Move 2 pixels at a time
            if not root.winfo_exists():
                break
        for i in range(100):
            move_down(dot, 2)
            if not root.winfo_exists():
                break
        for i in range(150):
            move_left(dot, 2)
            if not root.winfo_exists():
                break
        for i in range(100):
            move_up(dot, 2)
            if not root.winfo_exists():
                break
except:
    pass

root.mainloop()

