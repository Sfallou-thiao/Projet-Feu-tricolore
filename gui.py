import tkinter as tk
from tkinter import ttk

class GUI:
    def __init__(self, parent_frame, play_cb, pause_cb, stop_cb, reset_cb, scenario_cb, manual_cb, update_light_cb):
        self.parent = parent_frame
        
        main_frame = ttk.Frame(parent_frame, padding="10")
        main_frame.pack(fill="both", expand=True)
        
        # --- TITRES ---
        ttk.Label(main_frame, text="Contrôle du Carrefour", font=("Helvetica", 16, "bold")).pack(pady=5)
        ttk.Label(main_frame, text="Ville de Thies", font=("Helvetica", 12, "italic")).pack(pady=2)
        ttk.Separator(main_frame, orient="horizontal").pack(fill="x", pady=10)
        
        # État de la Simulation
        status_frame = ttk.LabelFrame(main_frame, text="État de la Simulation", padding="10")
        status_frame.pack(fill="x", pady=5)
        self.status_var = tk.StringVar(value="Arrêté")
        ttk.Label(status_frame, textvariable=self.status_var, foreground="blue", font=("Helvetica", 11)).pack()

        # État des Feux
        self.light_state_var = tk.StringVar(value="Voie Nord/Sud: VERT\nVoie Est/Ouest: ROUGE")
        light_frame = ttk.LabelFrame(main_frame, text="État des Feux", padding="10")
        light_frame.pack(fill="x", pady=5)
        ttk.Label(light_frame, textvariable=self.light_state_var, foreground="darkgreen", font=("Helvetica", 10, "bold")).pack()

        # --- CONTRÔLES ---
        ctrl_frame = ttk.LabelFrame(main_frame, text="Contrôles Simulation", padding="10")
        ctrl_frame.pack(fill="x", pady=5)
        btn_grid = ttk.Frame(ctrl_frame)
        btn_grid.pack()
        
        # Utilisation directe des callbacks passés en arguments
        ttk.Button(btn_grid, text="▶ Démarrer", command=play_cb, width=12).grid(row=0, column=0, padx=2, pady=2)
        ttk.Button(btn_grid, text="Pause", command=pause_cb, width=12).grid(row=0, column=1, padx=2, pady=2)
        ttk.Button(btn_grid, text="Stop", command=stop_cb, width=12).grid(row=1, column=0, padx=2, pady=2)
        ttk.Button(btn_grid, text="Réinitialiser", command=reset_cb, width=12).grid(row=1, column=1, padx=2, pady=2)

        # --- SCÉNARIOS ---
        scen_frame = ttk.LabelFrame(main_frame, text="Scénarios de Circulation", padding="10")
        scen_frame.pack(fill="x", pady=5)
        self.scenario_var = tk.StringVar(value="Normal")
        for s in ["Normal", "Heure de pointe", "Nuit", "Manuel"]:
            # On utilise lambda pour passer la valeur du scénario au callback
            ttk.Radiobutton(scen_frame, text=s, value=s, variable=self.scenario_var, 
                            command=lambda val=s: scenario_cb(val)).pack(anchor="w")

        # --- ACTION MANUELLE ---
        self.man_frame = ttk.LabelFrame(main_frame, text="Action Manuelle", padding="10")
        self.man_frame.pack(fill="x", pady=10)
        
        self.btn_manual = tk.Button(self.man_frame, text="🔄 CHANGER LES FEUX", 
                                   command=manual_cb, bg="#bdc3c7", fg="white", 
                                   font=("Helvetica", 10, "bold"), height=2, state="disabled")
        self.btn_manual.pack(fill="x")
        self.man_label = ttk.Label(self.man_frame, text="(Disponible en mode Manuel)", font=("Helvetica", 8, "italic"))
        self.man_label.pack()

    def update_status(self, status):
        """Met à jour le texte du statut (appelé par main.py)"""
        self.status_var.set(status)

    def update_stats(self, v_count, p_count):
        pass

    def update_light_display(self, state):
        mapping = {
            "V1_VERT": "Voie Nord/Sud: 🟢 VERT\nVoie Est/Ouest: 🔴 ROUGE",
            "V1_ORANGE": "Voie Nord/Sud: 🟠 ORANGE\nVoie Est/Ouest: 🔴 ROUGE",
            "V2_VERT": "Voie Nord/Sud: 🔴 ROUGE\nVoie Est/Ouest: 🟢 VERT",
            "V2_ORANGE": "Voie Nord/Sud: 🔴 ROUGE\nVoie Est/Ouest: 🟠 ORANGE",
            "NUIT": "Mode Nuit: 🟠 ORANGE CLIGNOTANT"
        }
        self.light_state_var.set(mapping.get(state, state))
        
        # Gestion visuelle du bouton manuel
        if self.scenario_var.get() == "Manuel":
            self.btn_manual.config(state="normal", bg="#e67e22")
        else:
            self.btn_manual.config(state="disabled", bg="#bdc3c7")