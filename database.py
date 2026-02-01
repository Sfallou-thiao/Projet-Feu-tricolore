import sqlite3
import datetime

class Database:
    def __init__(self, db_name="simulation_thies.db"):
        self.db_name = db_name
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Table des logs
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    type_action TEXT,
                    action TEXT,
                    etat_feu TEXT,
                    scenario TEXT,
                    id_voiture TEXT,
                    position_x REAL,
                    position_y REAL,
                    vitesse REAL
                )
            ''')
            
            # Table des statistiques (optionnel)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS stats (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    scenario TEXT,
                    vehicules INTEGER,
                    pietons INTEGER,
                    duree_simulation INTEGER
                )
            ''')
            
            conn.commit()

    def insert_log(self, type_action, action, etat_feu, scenario, id_voiture=None, pos_x=None, pos_y=None, vitesse=None):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO logs (type_action, action, etat_feu, scenario, id_voiture, position_x, position_y, vitesse)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (type_action, action, etat_feu, scenario, id_voiture, pos_x, pos_y, vitesse))
            conn.commit()
    
    def insert_stats(self, scenario, vehicules, pietons, duree):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO stats (scenario, vehicules, pietons, duree_simulation)
                VALUES (?, ?, ?, ?)
            ''', (scenario, vehicules, pietons, duree))
            conn.commit()
    
    def get_logs_by_scenario(self, scenario):
        """Récupère les logs d'un scénario spécifique"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM logs WHERE scenario = ? ORDER BY timestamp DESC LIMIT 100
            ''', (scenario,))
            return cursor.fetchall()