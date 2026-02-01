import datetime

class Logger:
    def __init__(self, database):
        self.db = database

    def log(self, type_action, action, etat_feu, scenario, id_voiture=None, pos_x=None, pos_y=None, vitesse=None):
        # Log to console for debugging
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Formatage pour l'affichage console
        if type_action == "VEHICULE":
            print(f"[{timestamp}] 🚗 {type_action} | {action} | ID: {id_voiture} | Feu: {etat_feu}")
        elif type_action == "PIETON":
            print(f"[{timestamp}] 🚶 {type_action} | {action} | ID: {id_voiture} | Feu: {etat_feu}")
        elif type_action == "FEU":
            print(f"[{timestamp}] 🚦 {type_action} | {action} | État: {etat_feu}")
        elif type_action == "SCENARIO":
            print(f"[{timestamp}] 📊 {type_action} | {action} | Scénario: {scenario}")
        elif type_action == "MANUEL":
            print(f"[{timestamp}] 👤 {type_action} | {action} | État: {etat_feu}")
        else:
            print(f"[{timestamp}] ⚙️ {type_action} | {action} | Scénario: {scenario}")
        
        # Log to database
        self.db.insert_log(type_action, action, etat_feu, scenario, id_voiture, pos_x, pos_y, vitesse)