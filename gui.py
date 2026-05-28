import tkinter as tk
from tkinter import ttk, messagebox
import math
from Formes import Rectangle, Cercle, Triangle
from packing_heuristic import PackingHeuristic

class PackingGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Packing 2D - Formes Multiples")
        self.root.geometry("1200x700")
        
        self.objets = []
        self.packing = None
        self.LARGEUR_CONTENEUR = 500
        self.HAUTEUR_CONTENEUR = 500
        self.FACTEUR_ECHELLE = 1
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configure l'interface utilisateur"""
        
        # Frame principale
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Panneau de gauche - Saisie
        left_frame = ttk.LabelFrame(main_frame, text="Ajouter des objets", padding="10")
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Type d'objet
        ttk.Label(left_frame, text="Type d'objet:").grid(row=0, column=0, sticky=tk.W)
        self.type_var = tk.StringVar(value="rectangle")
        type_combo = ttk.Combobox(left_frame, textvariable=self.type_var, 
                                   values=["rectangle", "cercle", "triangle"])
        type_combo.grid(row=0, column=1, padx=5, pady=5)
        
        # Paramètres selon le type
        ttk.Label(left_frame, text="Paramètre 1:").grid(row=1, column=0, sticky=tk.W)
        self.param1 = tk.StringVar()
        self.entry1 = ttk.Entry(left_frame, textvariable=self.param1, width=10)
        self.entry1.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(left_frame, text="Paramètre 2:").grid(row=2, column=0, sticky=tk.W)
        self.param2 = tk.StringVar()
        self.entry2 = ttk.Entry(left_frame, textvariable=self.param2, width=10)
        self.entry2.grid(row=2, column=1, padx=5, pady=5)
        
        # Info textes
        self.info_label = ttk.Label(left_frame, text="Rectangle: largeur, hauteur\nCercle: rayon\nTriangle: base", 
                                    foreground="gray")
        self.info_label.grid(row=3, column=0, columnspan=2, pady=5)
        
        # Boutons
        ttk.Button(left_frame, text="Ajouter objet", command=self.ajouter_objet).grid(row=4, column=0, columnspan=2, pady=5)
        ttk.Button(left_frame, text="Supprimer dernier", command=self.supprimer_dernier).grid(row=5, column=0, columnspan=2, pady=5)
        
        # Liste des objets
        ttk.Label(left_frame, text="Objets à placer:").grid(row=6, column=0, columnspan=2, pady=(10,0))
        self.liste_boxes = tk.Listbox(left_frame, height=15, width=30)
        self.liste_boxes.grid(row=7, column=0, columnspan=2, pady=5)
        
        # Taille du conteneur
        ttk.Label(left_frame, text="Taille du conteneur:").grid(row=8, column=0, columnspan=2, pady=(10,0))
        ttk.Label(left_frame, text="Largeur:").grid(row=9, column=0, sticky=tk.W)
        self.largeur_cont = tk.StringVar(value="500")
        ttk.Entry(left_frame, textvariable=self.largeur_cont, width=10).grid(row=9, column=1, pady=2)
        ttk.Label(left_frame, text="Hauteur:").grid(row=10, column=0, sticky=tk.W)
        self.hauteur_cont = tk.StringVar(value="500")
        ttk.Entry(left_frame, textvariable=self.hauteur_cont, width=10).grid(row=10, column=1, pady=2)
        
        # Algorithme
        ttk.Label(left_frame, text="Algorithme:").grid(row=11, column=0, columnspan=2, pady=(10,0))
        self.algo_var = tk.StringVar(value="premier_fit")
        algo_combo = ttk.Combobox(left_frame, textvariable=self.algo_var,
                                   values=["premier_fit", "meilleur_fit", "avec_rotation"])
        algo_combo.grid(row=12, column=0, columnspan=2, pady=5)
        
        # Bouton exécuter
        ttk.Button(left_frame, text="▶ EXÉCUTER", command=self.executer_packing,
                   style="Accent.TButton").grid(row=13, column=0, columnspan=2, pady=10)
        
        ttk.Button(left_frame, text="🔄 RAZ", command=self.reset).grid(row=14, column=0, columnspan=2, pady=5)
        
        # Panneau de droite - Visualisation
        right_frame = ttk.LabelFrame(main_frame, text="Visualisation", padding="10")
        right_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Canvas pour dessiner
        self.canvas = tk.Canvas(right_frame, width=self.LARGEUR_CONTENEUR, 
                                height=self.HAUTEUR_CONTENEUR, bg="white", 
                                highlightthickness=2, highlightbackground="black")
        self.canvas.pack()
        
        # Statistiques
        self.stats_label = ttk.Label(right_frame, text="", font=("Arial", 10))
        self.stats_label.pack(pady=5)
        
        # Légende
        self.legend_frame = ttk.LabelFrame(right_frame, text="Légende", padding="5")
        self.legend_frame.pack(pady=5, fill=tk.X)
        
        ttk.Label(self.legend_frame, text="🟦 Rectangle", foreground="blue").grid(row=0, column=0, padx=5)
        ttk.Label(self.legend_frame, text="🟢 Cercle", foreground="green").grid(row=0, column=1, padx=5)
        ttk.Label(self.legend_frame, text="🟧 Triangle", foreground="orange").grid(row=0, column=2, padx=5)
        
        # Mise à jour des champs selon le type
        type_combo.bind("<<ComboboxSelected>>", self.changer_type)
    
    def changer_type(self, event=None):
        """Met à jour les labels selon le type sélectionné"""
        type_obj = self.type_var.get()
        if type_obj == "rectangle":
            ttk.Label(self.entry1.master, text="Largeur:").grid(row=1, column=0, sticky=tk.W)
            ttk.Label(self.entry2.master, text="Hauteur:").grid(row=2, column=0, sticky=tk.W)
            self.info_label.config(text="Rectangle: largeur, hauteur")
            self.entry2.config(state="normal")
        elif type_obj == "cercle":
            ttk.Label(self.entry1.master, text="Rayon:").grid(row=1, column=0, sticky=tk.W)
            ttk.Label(self.entry2.master, text="").grid_forget()
            self.entry2.config(state="disabled")
            self.info_label.config(text="Cercle: rayon")
        elif type_obj == "triangle":
            ttk.Label(self.entry1.master, text="Base:").grid(row=1, column=0, sticky=tk.W)
            ttk.Label(self.entry2.master, text="").grid_forget()
            self.entry2.config(state="disabled")
            self.info_label.config(text="Triangle isocèle: base")
    
    def ajouter_objet(self):
        """Ajoute un objet à la liste"""
        type_obj = self.type_var.get()
        
        try:
            if type_obj == "rectangle":
                largeur = float(self.param1.get())
                hauteur = float(self.param2.get())
                if largeur <= 0 or hauteur <= 0:
                    raise ValueError
                objet = Rectangle(largeur, hauteur)
                texte = f"Rect {largeur}x{hauteur}"
            
            elif type_obj == "cercle":
                rayon = float(self.param1.get())
                if rayon <= 0:
                    raise ValueError
                objet = Cercle(rayon)
                texte = f"Cercle r={rayon}"
            
            elif type_obj == "triangle":
                base = float(self.param1.get())
                if base <= 0:
                    raise ValueError
                objet = Triangle(base)
                texte = f"Tri base={base}"
            
            else:
                return
            
            self.objets.append(objet)
            self.liste_boxes.insert(tk.END, texte)
            
            # Vider les champs
            self.param1.set("")
            self.param2.set("")
            
        except ValueError:
            messagebox.showerror("Erreur", "Veuillez entrer des valeurs valides (positifs)")
    
    def supprimer_dernier(self):
        """Supprime le dernier objet ajouté"""
        if self.objets:
            self.objets.pop()
            self.liste_boxes.delete(tk.END)
    
    def reset(self):
        """Reset complet"""
        self.objets = []
        self.liste_boxes.delete(0, tk.END)
        self.canvas.delete("all")
        self.dessiner_conteneur()
        self.stats_label.config(text="")
    
    def dessiner_conteneur(self):
        """Dessine le contour du conteneur"""
        self.canvas.delete("conteneur")
        self.canvas.create_rectangle(0, 0, self.LARGEUR_CONTENEUR, self.HAUTEUR_CONTENEUR,
                                      outline="black", width=3, tags="conteneur")
    
    def dessiner_objet(self, objet, couleur, tag):
        """Dessine un objet dans le canvas"""
        if objet.x < 0 or objet.y < 0:
            return
        
        x1 = objet.x * self.FACTEUR_ECHELLE
        y1 = objet.y * self.FACTEUR_ECHELLE
        x2 = x1 + objet.get_largeur() * self.FACTEUR_ECHELLE
        y2 = y1 + objet.get_hauteur() * self.FACTEUR_ECHELLE
        
        if objet.get_type() == "cercle":
            # Dessiner un cercle (ellipse)
            self.canvas.create_oval(x1, y1, x2, y2, fill=couleur, outline="black", tags=tag)
            # Afficher le rayon
            centre_x = (x1 + x2) / 2
            centre_y = (y1 + y2) / 2
            self.canvas.create_text(centre_x, centre_y, text=f"r={objet.rayon}", 
                                     font=("Arial", 8), tags=tag)
        elif objet.get_type() == "triangle":
            # Dessiner un triangle
            if objet.rotation % 180 == 0:
                # Pointe en haut
                px1, py1 = x1 + (x2 - x1) / 2, y1
                px2, py2 = x1, y2
                px3, py3 = x2, y2
            else:
                # Pointe à gauche
                px1, py1 = x1, y1 + (y2 - y1) / 2
                px2, py2 = x2, y1
                px3, py3 = x2, y2
            self.canvas.create_polygon(px1, py1, px2, py2, px3, py3, 
                                        fill=couleur, outline="black", tags=tag)
            self.canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, 
                                     text=f"b={objet.base}", font=("Arial", 8), tags=tag)
        else:
            # Dessiner un rectangle
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=couleur, outline="black", tags=tag)
            # Afficher les dimensions
            self.canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2,
                                     text=f"{objet.largeur}x{objet.hauteur}", 
                                     font=("Arial", 8), tags=tag)
    
    def executer_packing(self):
        """Exécute l'algorithme de packing"""
        if not self.objets:
            messagebox.showwarning("Attention", "Aucun objet à placer")
            return
        
        # Mettre à jour la taille du conteneur
        try:
            largeur = int(self.largeur_cont.get())
            hauteur = int(self.hauteur_cont.get())
            if largeur <= 0 or hauteur <= 0:
                raise ValueError
            self.LARGEUR_CONTENEUR = largeur
            self.HAUTEUR_CONTENEUR = hauteur
            self.FACTEUR_ECHELLE = min(500 / largeur, 500 / hauteur, 10)
            self.canvas.config(width=self.LARGEUR_CONTENEUR * self.FACTEUR_ECHELLE,
                              height=self.HAUTEUR_CONTENEUR * self.FACTEUR_ECHELLE)
        except ValueError:
            messagebox.showerror("Erreur", "Taille de conteneur invalide")
            return
        
        # Copier les objets pour ne pas modifier l'original
        import copy
        objets_a_placer = copy.deepcopy(self.objets)
        
        # Exécuter l'algorithme choisi
        packing = PackingHeuristic(self.LARGEUR_CONTENEUR, self.HAUTEUR_CONTENEUR)
        algo = self.algo_var.get()
        
        if algo == "premier_fit":
            packing.premier_fit(objets_a_placer)
        elif algo == "meilleur_fit":
            packing.meilleur_fit(objets_a_placer)
        else:
            packing.avec_rotation(objets_a_placer, essayer_rotation=True)
        
        # Afficher les résultats
        self.canvas.delete("all")
        self.dessiner_conteneur()
        
        couleurs = ["#90CAF9", "#A5D6A7", "#FFCC80", "#EF9A9A", "#CE93D8", 
                    "#80DEEA", "#FFF59D", "#F48FB1", "#81D4FA", "#C5E1A5"]
        
        places = 0
        non_places = 0
        
        for i, obj in enumerate(objets_a_placer):
            couleur = couleurs[i % len(couleurs)]
            tag = f"objet_{i}"
            self.dessiner_objet(obj, couleur, tag)
            if obj.x >= 0:
                places += 1
            else:
                non_places += 1
        
        # Afficher les statistiques
        nb_etageres = len(packing.etageres)
        self.stats_label.config(text=f"📊 {places} objets placés | {non_places} non placés | {nb_etageres} étagères utilisées")
        
        # Afficher un message si des objets n'ont pas été placés
        if non_places > 0:
            self.canvas.create_text(self.LARGEUR_CONTENEUR * self.FACTEUR_ECHELLE / 2,
                                    self.HAUTEUR_CONTENEUR * self.FACTEUR_ECHELLE + 20,
                                    text=f"⚠ {non_places} objet(s) non placé(s) - trop grand pour le conteneur",
                                    fill="red", font=("Arial", 10), tags="warning")


def main():
    root = tk.Tk()
    app = PackingGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()