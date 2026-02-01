import turtle
import time

class TrafficLight:
    def __init__(self, x, y, orientation="vertical", screen=None):
        self.x, self.y = x, y
        self.orientation = orientation
        self.state = "rouge"
        self.screen = screen
        self.drawer = turtle.RawTurtle(self.screen) if self.screen else turtle.Turtle()
        self.drawer.hideturtle()
        self.drawer.speed(0)
        self.last_blink = time.time()
        self.blink_on = True
        self.update_visual()

    def draw_structure(self):
        self.drawer.penup()
        self.drawer.color("#7f8c8d") 
        w, h = (30, 80) if self.orientation == "vertical" else (80, 30)
        self.drawer.goto(self.x - w/2, self.y - h/2)
        self.drawer.begin_fill()
        for _ in range(2):
            self.drawer.forward(w); self.drawer.left(90)
            self.drawer.forward(h); self.drawer.left(90)
        self.drawer.end_fill()
        self.drawer.color("black")
        self.drawer.goto(self.x - (w-4)/2, self.y - (h-4)/2)
        self.drawer.begin_fill()
        for _ in range(2):
            self.drawer.forward(w-4); self.drawer.left(90)
            self.drawer.forward(h-4); self.drawer.left(90)
        self.drawer.end_fill()

    def update_visual(self):
        self.drawer.clear()
        self.draw_structure()
        colors = [("black", "red"), ("black", "orange"), ("black", "lime")]
        if self.orientation == "vertical":
            positions = [(self.x, self.y + 22), (self.x, self.y), (self.x, self.y - 22)]
        else:
            positions = [(self.x - 22, self.y), (self.x, self.y), (self.x + 22, self.y)]
        for i, (px, py) in enumerate(positions):
            self.drawer.penup(); self.drawer.goto(px, py - 9)
            active = (self.state == "rouge" and i == 0) or (self.state == "orange" and i == 1) or \
                     (self.state == "vert" and i == 2) or (self.state == "orange_clignotant" and i == 1 and self.blink_on)
            self.drawer.color(colors[i][1] if active else colors[i][0])
            self.drawer.begin_fill(); self.drawer.circle(9); self.drawer.end_fill()

    def set_state(self, state):
        if self.state != state: self.state = state; self.update_visual()

    def tick(self):
        if self.state == "orange_clignotant" and time.time() - self.last_blink > 0.5:
            self.blink_on = not self.blink_on; self.last_blink = time.time(); self.update_visual()