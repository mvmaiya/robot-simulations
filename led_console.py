import time
import tkinter as tk

root = tk.Tk()
root.title("LED Simulator")

canvas = tk.Canvas(root, width=300, height=100)
canvas.pack()

# Draw 3 LEDs as circles
led_red = canvas.create_oval(20, 20, 60, 60, fill="gray")
led_green = canvas.create_oval(120, 20, 160, 60, fill="gray")
led_orange = canvas.create_oval(220, 20, 260, 60, fill="gray")
# arc = canvas.create_arc(20, 50, 190, 240, start=0, extent=110, fill="red")

def turn_on(led_object, color):
    canvas.itemconfig(led_object, fill=color)
    root.update()

def turn_off(led_object):
    canvas.itemconfig(led_object, fill="gray")
    root.update()

# Add a way to close the window gracefully
root.after(100, lambda: None)  # Start the event loop

try:
    while True:
        # Red LED
        turn_on(led_red, "red")
        turn_on(led_orange, "orange")
        turn_on(led_green, "green")
        time.sleep(1)
        turn_off(led_red)
        turn_off(led_orange)
        turn_off(led_green)
        time.sleep(1)
        
        # Blue LED
        # turn_on(led_green, "green")
        # time.sleep(0)

        # Green LED
        # turn_on(led_orange, "orange")
        # time.sleep(0)
        
        
        # Check if window is still open
        if not root.winfo_exists():
            break
            
except tk.TclError:
    # Window was closed
    pass
except KeyboardInterrupt:
    # Ctrl+C pressed
    pass

print("LED Simulator stopped")