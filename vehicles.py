import turtle
import random

class Entity:
    def __init__(self, id, direction, speed, color, type="car", screen=None):
        self.id = id
        self.direction = direction
        self.speed_factor = random.uniform(0.8, 1.2)
        self.base_speed = speed * self.speed_factor
        self.screen = screen
        self.color = color
        self.turtle = turtle.RawTurtle(screen) if screen else turtle.Turtle()
        self.turtle.penup()
        self.current_speed = self.base_speed
        
        lane_offset = 35 
        if direction == 'H':
            if random.choice([True, False]): 
                self.turtle.goto(-450, -lane_offset); self.heading = 0
            else:
                self.turtle.goto(450, lane_offset); self.heading = 180
        else:
            if random.choice([True, False]):
                self.turtle.goto(-lane_offset, 450); self.heading = 270
            else:
                self.turtle.goto(lane_offset, -450); self.heading = 90
        
        self.turtle.setheading(self.heading)
        self.register_shape()

    def register_shape(self):
        s = turtle.Shape("compound")
        s.addcomponent(((-10, -20), (-10, 20), (10, 20), (10, -20)), self.color, "black")
        s.addcomponent(((-8, -8), (-8, 6), (8, 6), (8,-8)), "#333333", "black")
        s.addcomponent(((-7, 6), (-7, 12), (7, 12), (7, 6)), "#add8e6", "black")
        s.addcomponent(((5, 18), (5, 20), (9, 20), (9, 18)), "yellow", "orange")
        s.addcomponent(((-9, 18), (-9, 20), (-5, 20), (-5, 18)), "yellow", "orange")
        s.addcomponent(((-7, -12), (-7, -9), (7, -9), (7, -12)), "#add8e6", "black")
        s.addcomponent(((5, -20), (5, -18), (9, -18), (9, -20)), "red", "darkred")
        s.addcomponent(((-9, -20), (-9, -18), (-5, -18), (-5, -20)), "red", "darkred")
        
        shape_name = f"car_{self.id}"
        self.screen.register_shape(shape_name, s)
        self.turtle.shape(shape_name)

    def move(self, v1_state, v2_state, others):
        x, y = self.turtle.position()
        stop_needed = False
        
        # --- ANTICOLLISION HAUTE DENSITÉ ---
        # Distance de sécurité plus courte pour l'effet "Heure de pointe"
        safe_dist = 55 + (self.current_speed * 10)
        limit_buffer = 60 # Seuil d'arrêt pour éviter l'emboîtement

        for other in others:
            if other == self: continue
            dist = self.turtle.distance(other.turtle)
            
            if dist < safe_dist:
                angle_to = self.turtle.towards(other.turtle)
                diff = abs(angle_to - self.heading)
                if diff > 180: diff = 360 - diff
                
                if diff < 30: # Cône de vision
                    stop_needed = True
                    # On colle à la vitesse de celui de devant
                    if self.current_speed > other.current_speed:
                        self.current_speed = other.current_speed
                    # Arrêt immédiat si trop proche
                    if dist < limit_buffer:
                        self.current_speed = 0
                    break

        # --- LOGIQUE DE CIRCULATION ---
        current_light = v2_state.lower() if self.direction == 'H' else v1_state.lower()
        stop_line = 90
        
        at_light = False
        if self.direction == 'H':
            if (self.heading == 0 and -140 < x < -stop_line) or \
               (self.heading == 180 and stop_line < x < 140):
                at_light = True
        else:
            if (self.heading == 270 and stop_line < y < 140) or \
               (self.heading == 90 and -140 < y < -stop_line):
                at_light = True

        if at_light and current_light == "rouge":
            stop_needed = True

        # --- MOUVEMENT ---
        if stop_needed:
            self.current_speed = max(0, self.current_speed - 0.6)
        else:
            if self.current_speed < self.base_speed:
                self.current_speed += 0.2
            elif self.current_speed > self.base_speed:
                self.current_speed -= 0.1
        
        self.turtle.forward(self.current_speed)

    def is_off_screen(self):
        x, y = self.turtle.position()
        return abs(x) > 500 or abs(y) > 500

    def remove(self):
        self.turtle.hideturtle()

class EntityManager:
    def __init__(self, screen=None):
        self.entities = []
        self.screen = screen
        self.colors = ["#e74c3c", "#3498db", "#f1c40f", "#9b59b6"]
        self.counter = 0

    def spawn(self, scenario):
        # En HEURE DE POINTE, le spawn_rate doit être élevé (ex: 0.15 dans scenario.py)
        if random.random() < scenario.car_spawn_rate:
            can_spawn = True
            # Réduction de l'espace de spawn pour permettre une file indienne
            min_dist = 75 if scenario.car_spawn_rate > 0.1 else 110
            
            spawn_points = [(-450, -35), (450, 35), (-35, 450), (35, -450)]
            for pt in spawn_points:
                for e in self.entities:
                    if e.turtle.distance(pt) < min_dist:
                        can_spawn = False
                        break
            
            if can_spawn:
                self.counter += 1
                direction = random.choice(['H', 'V'])
                speed = random.uniform(*scenario.car_speed_range)
                color = random.choice(self.colors)
                self.entities.append(Entity(f"V{self.counter}", direction, speed, color, screen=self.screen))

    def update(self, v1_state, v2_state, logger, scenario_name):
        for e in self.entities[:]:
            e.move(v1_state, v2_state, self.entities)
            if random.random() < 0.02: # Enregistre 2% des mouvements (ajustable)
                # On choisit le feu correspondant à la direction du véhicule
                current_f = v1_state if e.direction == 'V' else v2_state
                logger.log("VEHICULE", "Circulation", current_f, 
                           scenario_name, e.id, e.turtle.xcor(), e.turtle.ycor(), e.current_speed)
            if e.is_off_screen():
                e.remove()
                self.entities.remove(e)

    def clear_all(self):
        for e in self.entities: e.remove()
        self.entities = []