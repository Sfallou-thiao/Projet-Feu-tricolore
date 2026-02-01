class Scenario:
    def __init__(self, name, car_spawn_rate, car_speed_range, durations):
        self.name = name
        self.car_spawn_rate = car_spawn_rate  # Probabilité d'apparition (0.0 à 1.0)
        self.car_speed_range = car_speed_range # [vitesse_min, vitesse_max]
        self.durations = durations             # { "vert": sec, "orange": sec }

SCENARIOS = {
    "Normal": Scenario(
        "Normal",
        car_spawn_rate=0.06,         # Flux modéré (6% de chance par cycle)
        car_speed_range=[2.0, 3.5],
        durations={"vert": 7, "orange": 3}
    ),
    
    "Heure de pointe": Scenario(
        "Heure de pointe",
        car_spawn_rate=0.3,         # FLUX MASSIF (20% de chance : 4x plus que Normal)
        car_speed_range=[1.5, 2.5],  # Les voitures vont un peu moins vite car c'est dense
        durations={"vert": 12, "orange": 3} # Feux verts plus longs pour évacuer la foule
    ),
    
    "Nuit": Scenario(
        "Nuit",
        car_spawn_rate=0.005,        # Très peu de voitures
        car_speed_range=[4.0, 5.0],  # Les voitures roulent plus vite
        durations={"vert": 0, "orange": 0} # Orange clignotant géré par main.py
    ),
    
    "Manuel": Scenario(
        "Manuel",
        car_spawn_rate=0.05,
        car_speed_range=[2.0, 3.0],
        durations={"vert": 999, "orange": 0} # Contrôlé par l'utilisateur
    )
}