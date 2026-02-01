import turtle

class TurtleScene:
    def __init__(self, screen):
        self.screen = screen
        # Utilisation de RawTurtle pour l'intégration Tkinter
        self.drawer = turtle.RawTurtle(self.screen)
        self.drawer.hideturtle()
        self.drawer.speed(0)
        self.draw_crossroads()

    def draw_crossroads(self):
        """Dessine le carrefour avec les nouveaux passages piétons et le décor."""
        self.drawer.clear()
        self.screen.bgcolor("#2ecc71")  # Vert herbe
        
        # --- DESSIN DES ROUTES (Gris asphalte) ---
        self.drawer.penup()
        self.drawer.color("#34495e")  # Gris asphalte
        
        # Route horizontale (Largeur 100px)
        self.drawer.goto(-400, -50)
        self.drawer.begin_fill()
        for _ in range(2):
            self.drawer.forward(800)
            self.drawer.left(90)
            self.drawer.forward(100)
            self.drawer.left(90)
        self.drawer.end_fill()
        
        # Route verticale (Largeur 100px)
        self.drawer.goto(-50, -400)
        self.drawer.begin_fill()
        for _ in range(2):
            self.drawer.forward(100)
            self.drawer.left(90)
            self.drawer.forward(800)
            self.drawer.left(90)
        self.drawer.end_fill()

        # --- MARQUAGES AU SOL (Lignes de séparation jaune) ---
        self.drawer.color("yellow")
        self.drawer.pensize(2)
        # Lignes médianes discontinues pour guider les voitures
        self.draw_dashed_line(-400, 0, -60, 0)
        self.draw_dashed_line(60, 0, 400, 0)
        self.draw_dashed_line(0, -400, 0, -60)
        self.draw_dashed_line(0, 60, 0, 400)

        # --- CERCLE CENTRAL (Rond-point décoratif) ---
        self.drawer.penup()
        self.drawer.color("white")
        self.drawer.goto(0, -20)
        self.drawer.pendown()
        self.drawer.circle(20)

        # --- PASSAGES PIÉTONS RÉALISTES ---
        # Positionnés au centre de chaque voie pour plus de réalisme
        self.draw_zebra(85,0, "horizontal")   # Passage Nord
        self.draw_zebra(-85, 0, "horizontal")  # Passage Sud
        self.draw_zebra(0,-85, "vertical")    # Passage Ouest
        self.draw_zebra(0,85, "vertical")     # Passage Est

    def draw_dashed_line(self, x1, y1, x2, y2):
        """Dessine une ligne pointillée."""
        self.drawer.penup()
        self.drawer.goto(x1, y1)
        length = ((x2-x1)**2 + (y2-y1)**2)**0.5
        dash, gap = 15, 10
        steps = int(length / (dash + gap))
        for i in range(steps):
            self.drawer.pendown()
            self.drawer.goto(x1 + (x2-x1) * (i*(dash+gap) + dash) / length,
                             y1 + (y2-y1) * (i*(dash+gap) + dash) / length)
            self.drawer.penup()
            self.drawer.goto(x1 + (x2-x1) * ((i+1)*(dash+gap)) / length,
                             y1 + (y2-y1) * ((i+1)*(dash+gap)) / length)

    def draw_zebra(self, x_center, y_center, orientation):
        """Dessine les bandes blanches du passage piéton."""
        self.drawer.color("white")
        band_width = 8   # Largeur d'une bande
        band_length = 40 # Longueur d'une bande
        gap = 8          # Espace entre les bandes
        num_bands = 7    # Nombre de bandes par passage

        for i in range(num_bands):
            self.drawer.penup()
            # Centrage des bandes sur la route
            offset = (i - (num_bands - 1) / 2) * (band_width + gap)
            
            if orientation == "horizontal":
                self.drawer.goto(x_center - band_length / 2, y_center + offset)
                self.drawer.setheading(0)
            else:
                self.drawer.goto(x_center + offset, y_center - band_length / 2)
                self.drawer.setheading(90)
                
            self.drawer.pendown()
            self.drawer.begin_fill()
            for _ in range(2):
                self.drawer.forward(band_length)
                self.drawer.left(90)
                self.drawer.forward(band_width)
                self.drawer.left(90)
            self.drawer.end_fill()