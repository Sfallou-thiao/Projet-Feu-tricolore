import turtle
import tkinter as tk
import time
from database import Database
from logger import Logger
from scenarios import SCENARIOS
from turtle_scene import TurtleScene
from traffic_light import TrafficLight
from vehicles import EntityManager
from gui import GUI

class TrafficSimulation:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Simulation de Carrefour ")
        self.root.geometry("1200x800")
        
        sim_frame = tk.Frame(self.root, width=800, height=800)
        sim_frame.pack(side="left", fill="both", expand=True)
        
        self.canvas = tk.Canvas(sim_frame, width=800, height=800, bg="#2ecc71")
        self.canvas.pack()
        
        self.screen = turtle.TurtleScreen(self.canvas)
        self.screen.bgcolor("#2ecc71")
        self.screen.tracer(0)
        
        self.db = Database()
        self.logger = Logger(self.db)
        self.scene = TurtleScene(self.screen)
        
        # --- FEUX VÉHICULES ---
        self.lights_v = [
            TrafficLight(-75, 100, "vertical", screen=self.screen),
            TrafficLight(75, -100, "vertical", screen=self.screen)
        ]
        self.lights_h = [
            TrafficLight(-100, -75, "horizontal", screen=self.screen),
            TrafficLight(100, 75, "horizontal", screen=self.screen)
        ]
        
        self.entity_manager = EntityManager(screen=self.screen)
        self.running = False
        self.paused = False
        self.current_scenario_name = "Normal"
        self.last_state_change = time.time()
        self.cycle_state = "V1_VERT" 
        
        ctrl_frame = tk.Frame(self.root, width=400, height=800, bg="lightgray")
        ctrl_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        
        # Liaison correcte des fonctions de rappel (callbacks)
        self.gui = GUI(
            ctrl_frame,
            play_cb=self.play,
            pause_cb=self.pause,
            stop_cb=self.stop,
            reset_cb=self.reset,
            scenario_cb=self.change_scenario,
            manual_cb=self.manual_light,
            update_light_cb=self.update_light_display
        )
        
        self.apply_lights_state()
        self.update()
        self.root.mainloop()

    def play(self): 
        self.running = True
        self.paused = False
        self.gui.update_status("En cours")
        self.logger.log("SIMULATION", "Démarrage", self.cycle_state, self.current_scenario_name)

    def pause(self): 
        if self.running:
            self.paused = not self.paused
            status = "En pause" if self.paused else "En cours"
            self.gui.update_status(status)
            self.logger.log("SIMULATION", "Pause" if self.paused else "Reprise", self.cycle_state, self.current_scenario_name)

    def stop(self): 
        self.running = False
        self.paused = False
        self.gui.update_status("Arrêté")
        self.logger.log("SIMULATION", "Arrêt complet", self.cycle_state, self.current_scenario_name)

    def reset(self):
        self.stop()
        self.entity_manager.clear_all()
        self.cycle_state = "V1_VERT"
        self.last_state_change = time.time()
        self.apply_lights_state()
        self.screen.update()
        self.gui.update_status("Initialisé")
        self.gui.update_stats(0, 0)
        self.logger.log("SYSTEME", "Réinitialisation", self.cycle_state, self.current_scenario_name)

    def apply_lights_state(self):
        if self.cycle_state == "V1_VERT":
            for l in self.lights_v: l.set_state("vert")
            for l in self.lights_h: l.set_state("rouge")
        elif self.cycle_state == "V1_ORANGE":
            for l in self.lights_v: l.set_state("orange")
            for l in self.lights_h: l.set_state("rouge")
        elif self.cycle_state == "V2_VERT":
            for l in self.lights_v: l.set_state("rouge")
            for l in self.lights_h: l.set_state("vert")
        elif self.cycle_state == "V2_ORANGE":
            for l in self.lights_v: l.set_state("rouge")
            for l in self.lights_h: l.set_state("orange")
        elif self.cycle_state == "NUIT":
            for l in self.lights_v + self.lights_h: l.set_state("orange_clignotant")
        
        self.gui.update_light_display(self.cycle_state)

    def manual_light(self, action=None):
        if self.current_scenario_name == "Manuel":
            self.cycle_state = "V2_VERT" if "V1" in self.cycle_state else "V1_VERT"
            self.apply_lights_state()

    def change_scenario(self, name):
        self.current_scenario_name = name
        self.cycle_state = "NUIT" if name == "Nuit" else "V1_VERT"
        self.apply_lights_state()
        self.last_state_change = time.time()

    def update_light_display(self, state): 
        self.gui.update_light_display(state)

    def update_logic(self):
        if not self.running or self.paused: return
        
        scenario = SCENARIOS[self.current_scenario_name]
        now = time.time()
        elapsed = now - self.last_state_change

        if self.current_scenario_name not in ["Manuel", "Nuit"]:
            d = scenario.durations
            if self.cycle_state == "V1_VERT" and elapsed > d["vert"]:
                self.cycle_state = "V1_ORANGE"; self.last_state_change = now
            elif self.cycle_state == "V1_ORANGE" and elapsed > d["orange"]:
                self.cycle_state = "V2_VERT"; self.last_state_change = now
            elif self.cycle_state == "V2_VERT" and elapsed > d["vert"]:
                self.cycle_state = "V2_ORANGE"; self.last_state_change = now
            elif self.cycle_state == "V2_ORANGE" and elapsed > d["orange"]:
                self.cycle_state = "V1_VERT"; self.last_state_change = now
            self.apply_lights_state()

        for l in self.lights_v + self.lights_h: l.tick()
        self.entity_manager.spawn(scenario)
        self.entity_manager.update(self.lights_v[0].state, self.lights_h[0].state, self.logger, self.current_scenario_name)
        self.gui.update_stats(len(self.entity_manager.entities), 0)

    def update(self):
        self.update_logic()
        self.screen.update()
        self.root.after(10, self.update)

if __name__ == "__main__":
    TrafficSimulation()