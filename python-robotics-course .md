# Python Robotics Simulation Course
## From LEDs to Moving Robots

---

## Lesson 1: Understanding Your LED Simulator

Your LED simulator is a great starting point! Let's understand what each part does:

### Key Concepts in Your Code:
- **Canvas**: A drawing surface where we place visual elements
- **Shapes**: The circles (ovals) representing LEDs
- **State Changes**: Switching colors to simulate on/off
- **Time Control**: Using `sleep()` to control timing
- **Event Loop**: `root.update()` refreshes the display

### 🔧 Exercise 1.1: Modify Your LED Pattern
Try these modifications to understand control:

```python
# Challenge: Make LEDs blink in different patterns
# Try: All on together, then all off
# Try: Make them blink faster/slower
# Try: Add a yellow LED
```

---

## Lesson 2: Making Things Move

Now let's make objects move on screen - the foundation of robot simulation!

### Simple Moving Dot

```python
import tkinter as tk
import time

root = tk.Tk()
root.title("Moving Dot")

canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.pack()

# Create a dot (our first "robot")
dot = canvas.create_oval(10, 140, 30, 160, fill="blue")

# Movement function
def move_right(obj, distance):
    canvas.move(obj, distance, 0)  # move x pixels right, 0 pixels down
    root.update()
    time.sleep(0.01)  # Smooth animation

# Main loop
try:
    for i in range(100):
        move_right(dot, 2)  # Move 2 pixels at a time
        if not root.winfo_exists():
            break
except:
    pass

root.mainloop()
```

### Understanding Movement:
- `canvas.move(object, dx, dy)` moves objects by delta x and delta y
- Small movements + short delays = smooth animation
- The coordinate system: (0,0) is top-left

### 🔧 Exercise 2.1: Movement Patterns
```python
# Challenge 1: Make the dot move in a square pattern
# Challenge 2: Make it bounce back when it hits the edge
# Challenge 3: Add a second dot moving differently
```

---

## Lesson 3: Creating a Simple Robot

Let's build a robot that looks and moves like one!

### Basic Robot with Direction

```python
import tkinter as tk
import math
import time

class SimpleRobot:
    def __init__(self, canvas, x, y, color="red"):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.angle = 0  # Direction robot is facing (in degrees)
        
        # Robot body (square)
        self.body = canvas.create_rectangle(
            x-15, y-15, x+15, y+15, 
            fill=color, outline="black", width=2
        )
        
        # Direction indicator (line showing where robot faces)
        self.direction = canvas.create_line(
            x, y, x+20, y, 
            fill="black", width=3, arrow=tk.LAST
        )
    
    def move_forward(self, distance):
        # Calculate movement based on angle
        dx = distance * math.cos(math.radians(self.angle))
        dy = distance * math.sin(math.radians(self.angle))
        
        # Move both parts
        self.canvas.move(self.body, dx, dy)
        self.canvas.move(self.direction, dx, dy)
        
        # Update position
        self.x += dx
        self.y += dy
        
        self.canvas.update()
        time.sleep(0.02)
    
    def turn(self, degrees):
        self.angle += degrees
        
        # Update direction indicator
        end_x = self.x + 20 * math.cos(math.radians(self.angle))
        end_y = self.y + 20 * math.sin(math.radians(self.angle))
        
        self.canvas.coords(
            self.direction,
            self.x, self.y, end_x, end_y
        )
        
        self.canvas.update()
        time.sleep(0.02)

# Test the robot
root = tk.Tk()
root.title("Simple Robot")
canvas = tk.Canvas(root, width=500, height=400, bg="lightgray")
canvas.pack()

robot = SimpleRobot(canvas, 250, 200)

# Make robot move in a pattern
try:
    for _ in range(4):  # Square pattern
        for _ in range(20):
            robot.move_forward(3)
        robot.turn(90)
        
        if not root.winfo_exists():
            break
except:
    pass

root.mainloop()
```

### Key Robot Concepts:
- **Position tracking**: Keep x, y coordinates
- **Orientation**: Use angle to determine direction
- **Trigonometry**: Convert angle to x,y movement
- **Compound objects**: Multiple shapes moving together

### 🔧 Exercise 3.1: Robot Control
```python
# Challenge 1: Make the robot draw a circle
# Challenge 2: Add backward movement
# Challenge 3: Make robot change color when turning
```

---

## Lesson 4: Adding Sensors

Robots need to sense their environment! Let's add distance sensors.

### Robot with Distance Sensor

```python
import tkinter as tk
import math
import time

class RobotWithSensor:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.angle = 0
        
        # Robot body
        self.body = canvas.create_rectangle(
            x-15, y-15, x+15, y+15,
            fill="blue", outline="black", width=2
        )
        
        # Sensor beam (shows what robot "sees")
        self.sensor_beam = canvas.create_line(
            x, y, x+100, y,
            fill="yellow", width=2, dash=(5, 5)
        )
        
        # Sensor reading display
        self.sensor_text = canvas.create_text(
            x, y-25, text="Sensor: --",
            font=("Arial", 10)
        )
    
    def scan_distance(self, obstacles):
        """Check distance to nearest obstacle in front"""
        # Calculate sensor endpoint
        sensor_range = 100
        end_x = self.x + sensor_range * math.cos(math.radians(self.angle))
        end_y = self.y + sensor_range * math.sin(math.radians(self.angle))
        
        # Update sensor beam visual
        self.canvas.coords(
            self.sensor_beam,
            self.x, self.y, end_x, end_y
        )
        
        # Check distance to each obstacle
        min_distance = sensor_range
        for obs in obstacles:
            obs_coords = self.canvas.coords(obs)
            if len(obs_coords) == 4:  # Rectangle obstacle
                obs_x = (obs_coords[0] + obs_coords[2]) / 2
                obs_y = (obs_coords[1] + obs_coords[3]) / 2
                
                # Simple distance calculation
                distance = math.sqrt((obs_x - self.x)**2 + (obs_y - self.y)**2)
                
                # Check if obstacle is in sensor direction (simplified)
                angle_to_obs = math.degrees(math.atan2(obs_y - self.y, obs_x - self.x))
                angle_diff = abs(angle_to_obs - self.angle)
                
                if angle_diff < 30 and distance < min_distance:
                    min_distance = distance
        
        # Update sensor reading
        self.canvas.itemconfig(
            self.sensor_text,
            text=f"Sensor: {int(min_distance)}cm"
        )
        
        # Change sensor beam color based on distance
        if min_distance < 30:
            self.canvas.itemconfig(self.sensor_beam, fill="red")
        elif min_distance < 60:
            self.canvas.itemconfig(self.sensor_beam, fill="orange")
        else:
            self.canvas.itemconfig(self.sensor_beam, fill="yellow")
        
        return min_distance
    
    def move_forward(self, distance):
        dx = distance * math.cos(math.radians(self.angle))
        dy = distance * math.sin(math.radians(self.angle))
        
        self.canvas.move(self.body, dx, dy)
        self.canvas.move(self.sensor_beam, dx, dy)
        self.canvas.move(self.sensor_text, dx, dy)
        
        self.x += dx
        self.y += dy
        
        self.canvas.update()
        time.sleep(0.02)
    
    def turn(self, degrees):
        self.angle += degrees
        self.canvas.update()

# Test with obstacles
root = tk.Tk()
root.title("Robot with Sensor")
canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack()

# Create obstacles
obstacles = [
    canvas.create_rectangle(300, 150, 350, 200, fill="gray"),
    canvas.create_rectangle(150, 250, 200, 300, fill="gray"),
    canvas.create_rectangle(400, 250, 450, 300, fill="gray")
]

robot = RobotWithSensor(canvas, 100, 200)

# Robot behavior: move forward, avoid obstacles
try:
    while True:
        distance = robot.scan_distance(obstacles)
        
        if distance > 40:
            robot.move_forward(2)
        else:
            # Obstacle detected! Turn to avoid
            robot.turn(45)
        
        if not root.winfo_exists():
            break
except:
    pass

root.mainloop()
```

### Sensor Concepts:
- **Range detection**: Measure distance in a direction
- **Collision avoidance**: React to sensor readings
- **Visual feedback**: Show what robot "sees"
- **Decision making**: if-then logic based on sensors

### 🔧 Exercise 4.1: Sensor Challenges
```python
# Challenge 1: Add left and right sensors
# Challenge 2: Make robot find and approach an object
# Challenge 3: Implement wall-following behavior
```

---

## Lesson 5: VEX-Style Wheeled Robot

Let's create a differential drive robot like those used in VEX robotics!

### Differential Drive Robot

```python
import tkinter as tk
import math
import time

class VEXRobot:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.angle = 0
        
        # Robot dimensions
        self.width = 40
        self.height = 50
        
        # Create robot parts
        self.parts = []
        
        # Main chassis
        self.chassis = canvas.create_rectangle(
            x-20, y-25, x+20, y+25,
            fill="darkgray", outline="black", width=2
        )
        self.parts.append(self.chassis)
        
        # Left wheel
        self.left_wheel = canvas.create_rectangle(
            x-25, y-20, x-20, y+20,
            fill="black", outline="gray"
        )
        self.parts.append(self.left_wheel)
        
        # Right wheel
        self.right_wheel = canvas.create_rectangle(
            x+20, y-20, x+25, y+20,
            fill="black", outline="gray"
        )
        self.parts.append(self.right_wheel)
        
        # Front sensor mount
        self.sensor_mount = canvas.create_oval(
            x-5, y-30, x+5, y-25,
            fill="red", outline="darkred"
        )
        self.parts.append(self.sensor_mount)
        
        # Motor speeds (for differential drive)
        self.left_speed = 0
        self.right_speed = 0
    
    def set_motor_speeds(self, left, right):
        """Set individual motor speeds (-100 to 100)"""
        self.left_speed = max(-100, min(100, left))
        self.right_speed = max(-100, min(100, right))
    
    def update(self):
        """Update robot position based on motor speeds"""
        # Differential drive calculations
        if self.left_speed == self.right_speed:
            # Straight movement
            speed = self.left_speed / 20
            dx = speed * math.cos(math.radians(self.angle))
            dy = speed * math.sin(math.radians(self.angle))
            
            for part in self.parts:
                self.canvas.move(part, dx, dy)
            
            self.x += dx
            self.y += dy
        else:
            # Turning movement
            turn_rate = (self.right_speed - self.left_speed) / 50
            self.angle += turn_rate
            
            # Rotate around center
            self.rotate_robot(turn_rate)
            
            # Also move forward/backward based on average speed
            avg_speed = (self.left_speed + self.right_speed) / 40
            dx = avg_speed * math.cos(math.radians(self.angle))
            dy = avg_speed * math.sin(math.radians(self.angle))
            
            for part in self.parts:
                self.canvas.move(part, dx, dy)
            
            self.x += dx
            self.y += dy
        
        # Animate wheels (visual feedback)
        if self.left_speed != 0:
            self.canvas.itemconfig(
                self.left_wheel, 
                fill="green" if self.left_speed > 0 else "orange"
            )
        else:
            self.canvas.itemconfig(self.left_wheel, fill="black")
        
        if self.right_speed != 0:
            self.canvas.itemconfig(
                self.right_wheel,
                fill="green" if self.right_speed > 0 else "orange"
            )
        else:
            self.canvas.itemconfig(self.right_wheel, fill="black")
        
        self.canvas.update()
    
    def rotate_robot(self, angle_delta):
        """Rotate all parts around robot center"""
        # Convert to radians
        theta = math.radians(angle_delta)
        
        for part in self.parts:
            coords = self.canvas.coords(part)
            
            # Calculate center of part
            if len(coords) == 4:  # Rectangle
                part_cx = (coords[0] + coords[2]) / 2
                part_cy = (coords[1] + coords[3]) / 2
            else:  # Oval
                part_cx = (coords[0] + coords[2]) / 2
                part_cy = (coords[1] + coords[3]) / 2
            
            # Rotate around robot center
            dx = part_cx - self.x
            dy = part_cy - self.y
            
            new_dx = dx * math.cos(theta) - dy * math.sin(theta)
            new_dy = dx * math.sin(theta) + dy * math.cos(theta)
            
            # Move part to new position
            move_x = (new_dx - dx)
            move_y = (new_dy - dy)
            
            self.canvas.move(part, move_x, move_y)

# Demo: Remote control simulation
root = tk.Tk()
root.title("VEX-Style Robot")
canvas = tk.Canvas(root, width=700, height=500, bg="lightblue")
canvas.pack()

# Create field markings (like VEX field)
canvas.create_line(50, 50, 650, 50, fill="white", width=3)
canvas.create_line(50, 450, 650, 450, fill="white", width=3)
canvas.create_line(50, 50, 50, 450, fill="white", width=3)
canvas.create_line(650, 50, 650, 450, fill="white", width=3)

robot = VEXRobot(canvas, 350, 250)

# Control instructions
instructions = canvas.create_text(
    350, 20,
    text="Use Arrow Keys: ↑ Forward, ↓ Backward, ← Turn Left, → Turn Right",
    font=("Arial", 12)
)

# Keyboard control
def key_pressed(event):
    if event.keysym == 'Up':
        robot.set_motor_speeds(50, 50)  # Both motors forward
    elif event.keysym == 'Down':
        robot.set_motor_speeds(-50, -50)  # Both motors backward
    elif event.keysym == 'Left':
        robot.set_motor_speeds(-30, 30)  # Turn left
    elif event.keysym == 'Right':
        robot.set_motor_speeds(30, -30)  # Turn right

def key_released(event):
    robot.set_motor_speeds(0, 0)  # Stop

root.bind('<KeyPress>', key_pressed)
root.bind('<KeyRelease>', key_released)

# Main update loop
def update_loop():
    robot.update()
    root.after(20, update_loop)  # 50 FPS

update_loop()
root.mainloop()
```

### Differential Drive Concepts:
- **Two-wheel control**: Independent left/right motors
- **Tank drive**: Same speed = straight, different speed = turn
- **Realistic physics**: Rotation and translation combined
- **Keyboard control**: Interactive robot control

### 🔧 Exercise 5.1: Advanced Control
```python
# Challenge 1: Add smooth acceleration/deceleration
# Challenge 2: Implement "spin in place" move
# Challenge 3: Add game objects to collect
# Challenge 4: Create autonomous mode that navigates a path
```

---

## Lesson 6: Path Following Robot

Now let's make a robot that can follow a line or predetermined path!

### Line Following Robot

```python
import tkinter as tk
import math
import time

class LineFollowerRobot:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.angle = 0
        
        # Robot body
        self.body = canvas.create_oval(
            x-15, y-15, x+15, y+15,
            fill="purple", outline="black", width=2
        )
        
        # Line sensors (3 sensors)
        self.left_sensor = canvas.create_oval(
            x-12, y+15, x-8, y+19,
            fill="white", outline="black"
        )
        self.center_sensor = canvas.create_oval(
            x-2, y+15, x+2, y+19,
            fill="white", outline="black"
        )
        self.right_sensor = canvas.create_oval(
            x+8, y+15, x+12, y+19,
            fill="white", outline="black"
        )
        
        self.sensors = [self.left_sensor, self.center_sensor, self.right_sensor]
        self.all_parts = [self.body] + self.sensors
    
    def read_sensors(self):
        """Check if sensors are over the line"""
        readings = []
        
        for sensor in self.sensors:
            sensor_coords = self.canvas.coords(sensor)
            sensor_x = (sensor_coords[0] + sensor_coords[2]) / 2
            sensor_y = (sensor_coords[1] + sensor_coords[3]) / 2
            
            # Check if over black line (simplified)
            # In real implementation, would check canvas pixels
            overlapping = self.canvas.find_overlapping(
                sensor_x-1, sensor_y-1, sensor_x+1, sensor_y+1
            )
            
            # Check if overlapping with line
            on_line = False
            for item in overlapping:
                if item != sensor and item not in self.all_parts:
                    tags = self.canvas.gettags(item)
                    if 'line' in tags:
                        on_line = True
                        break
            
            readings.append(on_line)
            
            # Visual feedback
            self.canvas.itemconfig(
                sensor,
                fill="red" if on_line else "white"
            )
        
        return readings
    
    def follow_line(self):
        """Basic line following algorithm"""
        left, center, right = self.read_sensors()
        
        if center:
            # On track - move forward
            self.move_forward(2)
        elif left and not right:
            # Line is to the left - turn left
            self.turn(-5)
            self.move_forward(1)
        elif right and not left:
            # Line is to the right - turn right
            self.turn(5)
            self.move_forward(1)
        elif not left and not center and not right:
            # Lost the line - search for it
            self.turn(10)  # Sweep to find line
        else:
            # Multiple sensors on line - move forward
            self.move_forward(2)
    
    def move_forward(self, distance):
        dx = distance * math.cos(math.radians(self.angle))
        dy = distance * math.sin(math.radians(self.angle))
        
        for part in self.all_parts:
            self.canvas.move(part, dx, dy)
        
        self.x += dx
        self.y += dy
        
        self.canvas.update()
        time.sleep(0.01)
    
    def turn(self, degrees):
        self.angle += degrees
        
        # Rotate sensors around robot center
        theta = math.radians(degrees)
        
        for sensor in self.sensors:
            coords = self.canvas.coords(sensor)
            sx = (coords[0] + coords[2]) / 2
            sy = (coords[1] + coords[3]) / 2
            
            # Calculate rotation
            dx = sx - self.x
            dy = sy - self.y
            
            new_dx = dx * math.cos(theta) - dy * math.sin(theta)
            new_dy = dx * math.sin(theta) + dy * math.cos(theta)
            
            move_x = new_dx - dx
            move_y = new_dy - dy
            
            self.canvas.move(sensor, move_x, move_y)

# Create demo track
root = tk.Tk()
root.title("Line Following Robot")
canvas = tk.Canvas(root, width=800, height=600, bg="white")
canvas.pack()

# Draw a track (thick black line)
track_points = [
    (100, 300), (200, 300), (300, 280), (400, 260),
    (500, 260), (600, 280), (700, 320), (700, 400),
    (600, 440), (500, 460), (400, 460), (300, 440),
    (200, 400), (100, 360), (100, 300)
]

for i in range(len(track_points)-1):
    line = canvas.create_line(
        track_points[i][0], track_points[i][1],
        track_points[i+1][0], track_points[i+1][1],
        fill="black", width=20, tags="line",
        capstyle=tk.ROUND, joinstyle=tk.ROUND
    )

# Create robot at start of track
robot = LineFollowerRobot(canvas, 100, 280)

# Add start/stop button
running = False

def toggle_robot():
    global running
    running = not running
    button.config(text="Stop" if running else "Start")

button = tk.Button(root, text="Start", command=toggle_robot)
button.pack()

# Main loop
def update_loop():
    if running:
        robot.follow_line()
    root.after(10, update_loop)

update_loop()
root.mainloop()
```

### Line Following Concepts:
- **Multiple sensors**: Array of sensors for better tracking
- **Sensor feedback**: Visual indication of sensor state
- **Control algorithm**: Decision tree based on sensor readings
- **Error correction**: Adjusting direction to stay on track

### 🔧 Exercise 6.1: Path Improvements
```python
# Challenge 1: Add speed control (slow down on curves)
# Challenge 2: Implement PID control for smoother following
# Challenge 3: Handle intersections and branches
# Challenge 4: Add obstacle detection while following line
```

---

## Final Project: Build Your Own Robot Simulation

Now you have all the building blocks! Here are some project ideas:

### Project Ideas:

1. **Maze Solver Robot**
   - Use wall sensors
   - Implement right-hand rule or flood-fill algorithm
   - Track visited cells

2. **Soccer Playing Robot**
   - Ball detection and tracking
   - Goal scoring behavior
   - Multiple robot coordination

3. **Warehouse Robot**
   - Pick up and deliver packages
   - Path planning
   - Charging station behavior

4. **Swarm Robots**
   - Multiple simple robots
   - Emergent behavior
   - Communication between robots

5. **VEX Competition Simulator**
   - Game field with objects
   - Scoring system
   - Autonomous and driver control periods

### Template for Your Project:

```python
class YourRobot:
    def __init__(self, canvas, x, y):
        # Initialize your robot
        pass
    
    def sense(self):
        # Read sensors
        pass
    
    def think(self):
        # Make decisions
        pass
    
    def act(self):
        # Execute actions
        pass
    
    def update(self):
        self.sense()
        self.think()
        self.act()

# Your simulation environment
# Add obstacles, goals, etc.
# Implement game rules or tasks
```

---

## Key Takeaways

You've learned:
1. **Graphics basics**: Canvas, shapes, colors
2. **Animation**: Movement, rotation, smooth updates
3. **Robot structure**: Body, wheels, sensors
4. **Control systems**: Keyboard input, autonomous behavior
5. **Algorithms**: Line following, obstacle avoidance
6. **Physics simulation**: Differential drive, turning dynamics

## Next Steps
- Add more realistic physics (acceleration, friction)
- Implement computer vision (color detection)
- Create multi-robot systems
- Add sound effects and scoring
- Build a complete game or competition simulator

Remember: Start simple, test often, and gradually add complexity!