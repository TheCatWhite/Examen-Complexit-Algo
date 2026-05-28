import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from Formes import Rectangle, Cercle, Triangle
from packing_heuristic import PackingHeuristic
from brute_force import BruteForcePacking

class PackingGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Packing 2D - Brute Force Optimale")
        self.root.geometry("1300x750")
        
        self.objets = []
        self.packing = None
        self.LARGEUR_CONTENEUR = 400
        self.HAUTEUR_CONTENEUR = 400
        self.FACTEUR_ECHELLE = 1
        self.brute_force_running = False
        
        self.setup_ui()
    
    def setup_ui(self):
        # Frame principale
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Panneau gauche - Saisie
        left_frame = ttk.LabelFrame(main_frame, text="Ajouter des objets", padding="10")
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Type d'objet
        ttk.Label(left_frame, text="Type d'objet:").grid(row=0, column=0, sticky=tk.W)
        self.type_var = tk.StringVar(value="rectangle")
        type_combo = ttk.Combobox(left_frame, textvariable=self.type_var, 
                                   values=["rectangle", "cercle", "triangle"], width=15)
        type_combo.grid(row=0, column=1, padx=5, pady=5)
        
        # Paramètres
        ttk.Label(left_frame, text="Paramètre 1:").grid(row=1, column=0, sticky=tk.W)
        self.param1 = tk.StringVar()
        self.entry1 = ttk.Entry(left_frame, textvariable=self.param1, width=15)
        self.entry1.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(left_frame, text="Paramètre 2:").grid(row=2, column=0, sticky=tk.W)
        self.param2 = tk.StringVar()
        self.entry2 = ttk.Entry(left_frame, textvariable=self.param2, width=15)
        self.entry2.grid(row=2, column=1, padx=5, pady=5)
        
        # Info
        self.info_label = ttk.Label(left_frame, text="Rectangle: largeur, hauteur\nCercle: rayon\nTriangle: base", 
                                    foreground="gray")
        self.info_label.grid(row=3, column=0, columnspan=2, pady=5)
        
        # Boutons
        ttk.Button(left_frame, text="➕ Ajouter objet", command=self.ajouter_objet).grid(row=4, column=0, columnspan=2, pady=5)
        ttk.Button(left_frame, text="❌ Supprimer dernier", command=self.supprimer_dernier).grid(row=5, column=0, columnspan=2, pady=5)
        
        # Liste des objets
        ttk.Label(left_frame, text="Objets à placer:").grid(row=6, column=0, columnspan=2, pady=(10,0))
        self.liste_boxes = tk.Listbox(left_frame, height=12, width=35)
        self.liste_boxes.grid(row=7, column=0, columnspan=2, pady=5)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(left_frame, orient=tk.VERTICAL, command=self.liste_boxes.yview)
        scrollbar.grid(row=7, column=2, sticky=tk.NS)
        self.liste_boxes.config(yscrollcommand=scrollbar.set)
        
        # Taille du conteneur
        ttk.Label(left_frame, text="Taille du conteneur:").grid(row=8, column=0, columnspan=2, pady=(10,0))
        size_frame = ttk.Frame(left_frame)
        size_frame.grid(row=9, column=0, columnspan=2, pady=5)
        ttk.Label(size_frame, text="L:").pack(side=tk.LEFT)
        self.largeur_cont = tk.StringVar(value="400")
        ttk.Entry(size_frame, textvariable=self.largeur_cont, width=8).pack(side=tk.LEFT, padx=5)
        ttk.Label(size_frame, text="H:").pack(side=tk.LEFT)
        self.hauteur_cont = tk.StringVar(value="400")
        ttk.Entry(size_frame, textvariable=self.hauteur_cont, width=8).pack(side=tk.LEFT, padx=5)
        
        # Options de rotation
        self.rotation_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(left_frame, text="Autoriser les rotations", 
                        variable=self.rotation_var).grid(row=10, column=0, columnspan=2, pady=5)
        
        # Séparateur
        ttk.Separator(left_frame, orient='horizontal').grid(row=11, column=0, columnspan=2, sticky=tk.EW, pady=10)
        
        # Algorithmes
        ttk.Label(left_frame, text="Algorithmes heuristiques:").grid(row=12, column=0, columnspan=2, pady=5)
        
        ttk.Button(left_frame, text="🚀 First-Fit", command=lambda: self.executer_packing("first_fit"),
                   width=20).grid(row=13, column=0, columnspan=2, pady=2)
        ttk.Button(left_frame, text="🎯 Best-Fit", command=lambda: self.executer_packing("best_fit"),
                   width=20).grid(row=14, column=0, columnspan=2, pady=2)
        ttk.Button(left_frame, text="🔄 Avec rotation", command=lambda: self.executer_packing("rotation"),
                   width=20).grid(row=15, column=0, columnspan=2, pady=2)
        
        ttk.Separator(left_frame, orient='horizontal').grid(row=16, column=0, columnspan=2, sticky=tk.EW, pady=10)
        
        # Brute Force
        ttk.Label(left_frame, text="Solution EXACTE (Brute Force):", 
                  foreground="red").grid(row=17, column=0, columnspan=2, pady=5)
        
        self.bf_button = ttk.Button(left_frame, text="⚡ BRUTE FORCE (optimal)", 
                                     command=self.executer_brute_force, width=20)
        self.bf_button.grid(row=18, column=0, columnspan=2, pady=2)
        
        self.progress_var = tk.StringVar(value="")
        ttk.Label(left_frame, textvariable=self.progress_var, foreground="blue").grid(row=19, column=0, columnspan=2, pady=2)
        
        ttk.Button(left_frame, text="🔄 RAZ complet", command=self.reset, 
                   width=20).grid(row=20, column=0, columnspan=2, pady=10)
        
        # Panneau droit - Visualisation
        right_frame = ttk.LabelFrame(main_frame, text="Visualisation", padding="10")
        right_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Canvas avec scrollbar
        canvas_frame = ttk.Frame(right_frame)
        canvas_frame.pack()
        
        self.canvas = tk.Canvas(canvas_frame, width=500, height=500, bg="white", 
                                 highlightthickness=2, highlightbackground="black")
        self.canvas.pack()
        
        # Statistiques
        self.stats_label = ttk.Label(right_frame, text="", font=("Arial", 10), justify=tk.LEFT)
        self.stats_label.pack(pady=5, fill=tk.X)
        
        # Légende
        self.setup_legend(right_frame)
        
        # Lier l'événement de changement de type
        type_combo.bind("<<ComboboxSelected>>", self.changer_type)
    
    def setup_legend(self, parent):
        legend_frame = ttk.LabelFrame(parent, text="Légende", padding="5")
        legend_frame.pack(pady=5, fill=tk.X)
        
        colors = [("🟦 Rectangle", "#90CAF9"), ("🟢 Cercle", "#A5D6A7"), ("🟧 Triangle", "#FFCC80")]
        
        for i, (text, color) in enumerate(colors):
            ttk.Label(legend_frame, text=text, foreground=color).grid(row=0, column=i, padx=10)
    
    def changer_type(self, event=None):
        type_obj = self.type_var.get()
        if type_obj == "rectangle":
            self.entry2.config(state="normal")
            self.info_label.config(text="Rectangle: largeur, hauteur")
        elif type_obj == "cercle":
            self.entry2.config(state="disabled")
            self.info_label.config(text="Cercle: rayon")
        elif type_obj == "triangle":
            self.entry2.config(state="disabled")
            self.info_label.config(text="Triangle isocèle: base")
    
    def ajouter_objet(self):
        type_obj = self.type_var.get()
        
        try:
            if type_obj == "rectangle":
                largeur = float(self.param1.get())
                hauteur = float(self.param2.get())
                if largeur <= 0 or hauteur <= 0:
                    raise ValueError
                objet = Rectangle(largeur, hauteur)
                texte = f"Rectangle {largeur}x{hauteur}"
            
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
                texte = f"Triangle base={base}"
            
            else:
                return
            
            self.objets.append(objet)
            self.liste_boxes.insert(tk.END, texte)
            self.param1.set("")
            self.param2.set("")
            
        except ValueError:
            messagebox.showerror("Erreur", "Veuillez entrer des valeurs valides (>0)")
    
    def supprimer_dernier(self):
        if self.objets:
            self.objets.pop()
            self.liste_boxes.delete(tk.END)
    
    def reset(self):
        self.objets = []
        self.liste_boxes.delete(0, tk.END)
        self.canvas.delete("all")
        self.dessiner_conteneur()
        self.stats_label.config(text="")
        self.progress_var.set("")
    
    def dessiner_conteneur(self):
        self.canvas.delete("conteneur")
        self.canvas.create_rectangle(0, 0, self.LARGEUR_CONTENEUR, self.HAUTEUR_CONTENEUR,
                                      outline="black", width=3, tags="conteneur")
    
    def dessiner_objet(self, objet, couleur, tag):
        if objet.x < 0 or objet.y < 0:
            return
        
        x1 = objet.x * self.FACTEUR_ECHELLE
        y1 = objet.y * self.FACTEUR_ECHELLE
        x2 = x1 + objet.get_largeur() * self.FACTEUR_ECHELLE
        y2 = y1 + objet.get_hauteur() * self.FACTEUR_ECHELLE
        
        if objet.get_type() == "cercle":
            self.canvas.create_oval(x1, y1, x2, y2, fill=couleur, outline="black", tags=tag)
            cx, cy = (x1+x2)/2, (y1+y2)/2
            self.canvas.create_text(cx, cy, text=f"r={objet.rayon}", font=("Arial", 8), tags=tag)
        elif objet.get_type() == "triangle":
            if objet.rotation % 180 == 0:
                px1, py1 = x1 + (x2-x1)/2, y1
                px2, py2 = x1, y2
                px3, py3 = x2, y2
            else:
                px1, py1 = x1, y1 + (y2-y1)/2
                px2, py2 = x2, y1
                px3, py3 = x2, y2
            self.canvas.create_polygon(px1, py1, px2, py2, px3, py3, 
                                        fill=couleur, outline="black", tags=tag)
            self.canvas.create_text((x1+x2)/2, (y1+y2)/2, 
                                     text=f"b={objet.base}", font=("Arial", 8), tags=tag)
        else:
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=couleur, outline="black", tags=tag)
            self.canvas.create_text((x1+x2)/2, (y1+y2)/2,
                                     text=f"{int(objet.largeur)}x{int(objet.hauteur)}", 
                                     font=("Arial", 8), tags=tag)
    
    def executer_packing(self, algo_type):
        if not self.objets:
            messagebox.showwarning("Attention", "Aucun objet à placer")
            return
        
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
        
        import copy
        objets_copy = copy.deepcopy(self.objets)
        
        packing = PackingHeuristic(self.LARGEUR_CONTENEUR, self.HAUTEUR_CONTENEUR)
        
        if algo_type == "first_fit":
            resultat = packing.premier_fit(objets_copy)
        elif algo_type == "best_fit":
            resultat = packing.meilleur_fit(objets_copy)
        else:
            resultat = packing.avec_rotation(objets_copy, essayer_rotation=True)
        
        self.afficher_resultat(resultat, packing.etageres)
    
    def executer_brute_force(self):
        if not self.objets:
            messagebox.showwarning("Attention", "Aucun objet à placer")
            return
        
        if len(self.objets) > 8:
            if not messagebox.askyesno("Attention", 
                                       f"Brute force avec {len(self.objets)} objets peut être TRÈS lent.\n"
                                       "Continuer quand même ?"):
                return
        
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
        
        self.brute_force_running = True
        self.bf_button.config(state="disabled", text="⏳ Recherche en cours...")
        self.progress_var.set("Recherche de la solution optimale...")
        
        # Exécuter dans un thread séparé
        thread = threading.Thread(target=self.run_brute_force)
        thread.daemon = True
        thread.start()
    
    def run_brute_force(self):
        import copy
        objets_copy = copy.deepcopy(self.objets)
        
        def update_progress(nb_combinaisons, total):
            self.root.after(0, lambda: self.progress_var.set(f"Combinaisons testées: {nb_combinaisons:,}"))
        
        bf = BruteForcePacking(self.LARGEUR_CONTENEUR, self.HAUTEUR_CONTENEUR)
        start_time = time.time()
        
        resultat = bf.brute_force(objets_copy, avec_rotation=self.rotation_var.get(), 
                                   callback=update_progress)
        
        temps = time.time() - start_time
        stats = bf.get_statistiques()
        
        # Construire les étagères à partir du résultat
        etageres = []
        objets_par_y = {}
        for obj in resultat:
            if obj.x >= 0:
                if obj.y not in objets_par_y:
                    objets_par_y[obj.y] = []
                objets_par_y[obj.y].append(obj)
        
        for y, objs in sorted(objets_par_y.items()):
            hauteur_max = max(o.get_hauteur() for o in objs)
            largeur_totale = sum(o.get_largeur() for o in objs)
            etageres.append([y, hauteur_max, largeur_totale, objs])
        
        self.root.after(0, lambda: self.afficher_brute_force_resultat(resultat, etageres, stats, temps))
    
    def afficher_brute_force_resultat(self, resultat, etageres, stats, temps):
        self.afficher_resultat(resultat, etageres)
        
        self.stats_label.config(text=f"📊 SOLUTION OPTIMALE (Brute Force) | "
                                      f"Temps: {temps:.2f}s | "
                                      f"Combinaisons: {stats['nb_combinaisons']:,} | "
                                      f"Taux occupation: {stats['taux_occupation']:.1f}%")
        
        self.bf_button.config(state="normal", text="⚡ BRUTE FORCE (optimal)")
        self.progress_var.set(f"✓ Solution optimale trouvée en {temps:.2f}s")
        self.brute_force_running = False
    
    def afficher_resultat(self, objets, etageres):
        self.canvas.delete("all")
        self.dessiner_conteneur()
        
        couleurs = ["#90CAF9", "#A5D6A7", "#FFCC80", "#EF9A9A", "#CE93D8", 
                    "#80DEEA", "#FFF59D", "#F48FB1", "#81D4FA", "#C5E1A5"]
        
        places = 0
        non_places = 0
        
        for i, obj in enumerate(objets):
            if obj.x >= 0:
                couleur = couleurs[i % len(couleurs)]
                self.dessiner_objet(obj, couleur, f"objet_{i}")
                places += 1
            else:
                non_places += 1
        
        algo_name = "Brute Force" if hasattr(self, 'brute_force_running') else "Heuristique"
        nb_etageres = len(etageres)
        
        self.stats_label.config(text=f"📊 {places} objets placés | {non_places} non placés | "
                                     f"{nb_etageres} étagères | Algo: {algo_name}")
        
        if non_places > 0:
            self.canvas.create_text(self.LARGEUR_CONTENEUR * self.FACTEUR_ECHELLE / 2,
                                    self.HAUTEUR_CONTENEUR * self.FACTEUR_ECHELLE + 20,
                                    text=f"⚠ {non_places} objet(s) non placé(s)",
                                    fill="red", font=("Arial", 10), tags="warning")


def main():
    root = tk.Tk()
    app = PackingGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()