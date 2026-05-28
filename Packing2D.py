from Rectangle import Rectangle

class Packing2D:
    def __init__(self, rectangles, largeur_totale, hauteur_totale):
        self.rectangles = rectangles        
        self.LARGEUR = largeur_totale      
        self.HAUTEUR = hauteur_totale
    
    # ========== NFDH (la plus simple !) ==========
    def nfdh(self):
        """Next-Fit - Place les rectangles un par un dans l'étagère courante"""
        # Trier par hauteur décroissante
        self.rectangles.sort(key=lambda r: r.hauteur, reverse=True)
        
        # Variables simples
        x = 0           # position horizontale
        y = 0           # position verticale
        hauteur_etagere = 0
        
        for r in self.rectangles:
            # Si trop grand, on ignore
            if r.largeur > self.LARGEUR or r.hauteur > self.HAUTEUR:
                r.x = -1
                r.y = -1
                continue
            
            # Si pas assez de largeur, on descend à l'étagère suivante
            if x + r.largeur > self.LARGEUR:
                y += hauteur_etagere   # descend
                x = 0                  # retour à gauche
                hauteur_etagere = 0
            
            # Si plus de place en hauteur
            if y + r.hauteur > self.HAUTEUR:
                r.x = -1
                r.y = -1
                continue
            
            # Placer le rectangle
            r.x = x
            r.y = y
            x += r.largeur
            hauteur_etagere = max(hauteur_etagere, r.hauteur)
        
        return self.rectangles
    
    # ========== FFDH (un peu plus complexe) ==========
    def ffdh(self):
        """First-Fit - Cherche la PREMIÈRE étagère qui peut accueillir le rectangle"""
        self.rectangles.sort(key=lambda r: r.hauteur, reverse=True)
        
        # Liste des étagères : chaque étagère = [y, hauteur, x_courant]
        etageres = []  # ex: [[0, 5, 0], [5, 4, 0], ...]
        
        for r in self.rectangles:
            if r.largeur > self.LARGEUR or r.hauteur > self.HAUTEUR:
                r.x = -1
                r.y = -1
                continue
            
            place = False
            
            # Parcourir les étagères existantes
            for i in range(len(etageres)):
                y_etagere, h_etagere, x_etagere = etageres[i]
                
                # Vérifier si le rectangle peut être placé
                if x_etagere + r.largeur <= self.LARGEUR and h_etagere >= r.hauteur:
                    # Placer ici
                    r.x = x_etagere
                    r.y = y_etagere
                    etageres[i][2] += r.largeur  # augmenter x_courant
                    place = True
                    break
            
            # Si pas de place, créer une nouvelle étagère
            if not place:
                # Calculer la hauteur en bas de toutes les étagères
                y_nouvelle = 0
                for e in etageres:
                    if e[0] + e[1] > y_nouvelle:
                        y_nouvelle = e[0] + e[1]
                
                if y_nouvelle + r.hauteur <= self.HAUTEUR:
                    r.x = 0
                    r.y = y_nouvelle
                    etageres.append([y_nouvelle, r.hauteur, r.largeur])
                else:
                    r.x = -1
                    r.y = -1
        
        return self.rectangles
    
    # ========== BFDH (meilleur fit) ==========
    def bfdh(self):
        """Best-Fit - Cherche l'étagère qui laisse le MOINS de place"""
        self.rectangles.sort(key=lambda r: r.hauteur, reverse=True)
        
        etageres = []  # chaque étagère = [y, hauteur, x_courant]
        
        for r in self.rectangles:
            if r.largeur > self.LARGEUR or r.hauteur > self.HAUTEUR:
                r.x = -1
                r.y = -1
                continue
            
            meilleure_etagere = -1
            meilleur_espace = float('inf')
            
            # Chercher la MEILLEURE étagère (celle qui laisse le moins d'espace)
            for i in range(len(etageres)):
                y_etagere, h_etagere, x_etagere = etageres[i]
                
                if x_etagere + r.largeur <= self.LARGEUR and h_etagere >= r.hauteur:
                    espace_restant = self.LARGEUR - (x_etagere + r.largeur)
                    if espace_restant < meilleur_espace:
                        meilleur_espace = espace_restant
                        meilleure_etagere = i
            
            # Si on a trouvé une étagère
            if meilleure_etagere >= 0:
                y_etagere, h_etagere, x_etagere = etageres[meilleure_etagere]
                r.x = x_etagere
                r.y = y_etagere
                etageres[meilleure_etagere][2] += r.largeur
            
            # Sinon, créer une nouvelle étagère
            else:
                y_nouvelle = 0
                for e in etageres:
                    if e[0] + e[1] > y_nouvelle:
                        y_nouvelle = e[0] + e[1]
                
                if y_nouvelle + r.hauteur <= self.HAUTEUR:
                    r.x = 0
                    r.y = y_nouvelle
                    etageres.append([y_nouvelle, r.hauteur, r.largeur])
                else:
                    r.x = -1
                    r.y = -1
        
        return self.rectangles
    
    def brute_force(self):
	    """Version très simple pour comprendre le backtracking"""
	    # Sauvegarder les positions
	    for r in self.rectangles:
	        r.x = -1
	        r.y = -1
	    
	    self.meilleure_solution = None
	    self.min_etageres = float('inf')
	    
	    # Trier pour mieux fonctionner
	    self.rectangles.sort(key=lambda r: r.hauteur, reverse=True)
	    
	    # Liste simple des étagères : chaque étagère = [y, hauteur, x_courant, rectangles_places]
	    etageres = []
	    
	    def dfs(profondeur):
	        """Place le rectangle à profondeur"""
	        if profondeur == len(self.rectangles):
	            # Tous les rectangles sont placés
	            if len(etageres) < self.min_etageres:
	                self.min_etageres = len(etageres)
	                # Sauvegarder les positions
	                self.meilleure_solution = []
	                for r in self.rectangles:
	                    self.meilleure_solution.append((r.x, r.y))
	            return
	        
	        rect = self.rectangles[profondeur]
	        
	        # Cas 1: Essayer de mettre dans une étagère existante
	        for i in range(len(etageres)):
	            # Accès direct sans dépaquetage (plus simple et sûr)
	            if etageres[i][2] + rect.largeur <= self.LARGEUR and etageres[i][1] >= rect.hauteur:
	                # Placer
	                rect.x = etageres[i][2]
	                rect.y = etageres[i][0]
	                etageres[i][2] += rect.largeur
	                etageres[i][3].append(rect)
	                
	                dfs(profondeur + 1)
	                
	                # Annuler (backtrack)
	                etageres[i][2] -= rect.largeur
	                etageres[i][3].pop()
	                rect.x = -1
	                rect.y = -1
	        
	        # Cas 2: Créer une nouvelle étagère
	        # Calculer la hauteur du bas
	        y_bas = 0
	        for e in etageres:
	            if e[0] + e[1] > y_bas:
	                y_bas = e[0] + e[1]
	        
	        if y_bas + rect.hauteur <= self.HAUTEUR:
	            rect.x = 0
	            rect.y = y_bas
	            etageres.append([y_bas, rect.hauteur, rect.largeur, [rect]])
	            
	            dfs(profondeur + 1)
	            
	            # Annuler
	            etageres.pop()
	            rect.x = -1
	            rect.y = -1
	    
	    dfs(0)
	    
	    # Restaurer la meilleure solution
	    if self.meilleure_solution:
	        for i, r in enumerate(self.rectangles):
	            r.x, r.y = self.meilleure_solution[i]
	    
	    return self.rectangles


    def rotation_brute_force(self):
        """
        Version brute force avec ROTATION possible des rectangles.
        Chaque rectangle peut être placé à l'endroit (largeur, hauteur)
        OU tourné de 90° (hauteur, largeur) si cela permet un meilleur placement.
        """
        # Sauvegarder les positions et dimensions originales
        for r in self.rectangles:
            r.x = -1
            r.y = -1
        
        # Sauvegarder les dimensions originales pour les restaurer à la fin
        dimensions_originales = [(r.largeur, r.hauteur) for r in self.rectangles]
        
        self.meilleure_solution = None
        self.meilleure_solution_dimensions = None
        self.min_etageres = float('inf')
        
        # Trier par hauteur maximale (pour mieux fonctionner)
        self.rectangles.sort(key=lambda r: max(r.largeur, r.hauteur), reverse=True)
        
        # Liste des étagères : chaque étagère = [y, hauteur, x_courant, rectangles_places]
        etageres = []
        
        def dfs(profondeur):
            """Place le rectangle à profondeur en essayant les deux orientations"""
            if profondeur == len(self.rectangles):
                # Tous les rectangles sont placés
                if len(etageres) < self.min_etageres:
                    self.min_etageres = len(etageres)
                    # Sauvegarder les positions ET les dimensions (orientation)
                    self.meilleure_solution = []
                    self.meilleure_solution_dimensions = []
                    for r in self.rectangles:
                        self.meilleure_solution.append((r.x, r.y))
                        self.meilleure_solution_dimensions.append((r.largeur, r.hauteur))
                return
            
            rect = self.rectangles[profondeur]
            
            # Sauvegarder les dimensions originales du rectangle
            largeur_originale = rect.largeur
            hauteur_originale = rect.hauteur
            
            # Liste des orientations à essayer
            orientations = []
            
            # Orientation 1: normale
            orientations.append((largeur_originale, hauteur_originale))
            
            # Orientation 2: rotation 90° (si différent, sinon doublon)
            if largeur_originale != hauteur_originale:
                orientations.append((hauteur_originale, largeur_originale))
            
            # Essayer chaque orientation
            for largeur_test, hauteur_test in orientations:
                # Appliquer l'orientation temporairement
                rect.largeur = largeur_test
                rect.hauteur = hauteur_test
                
                # Vérifier si le rectangle est trop grand pour le conteneur
                if rect.largeur > self.LARGEUR or rect.hauteur > self.HAUTEUR:
                    continue
                
                # Cas 1: Essayer de mettre dans une étagère existante
                for i in range(len(etageres)):
                    if etageres[i][2] + rect.largeur <= self.LARGEUR and etageres[i][1] >= rect.hauteur:
                        # Placer
                        rect.x = etageres[i][2]
                        rect.y = etageres[i][0]
                        etageres[i][2] += rect.largeur
                        etageres[i][3].append(rect)
                        
                        dfs(profondeur + 1)
                        
                        # Annuler (backtrack)
                        etageres[i][2] -= rect.largeur
                        etageres[i][3].pop()
                        rect.x = -1
                        rect.y = -1
                
                # Cas 2: Créer une nouvelle étagère
                # Calculer la hauteur du bas
                y_bas = 0
                for e in etageres:
                    if e[0] + e[1] > y_bas:
                        y_bas = e[0] + e[1]
                
                if y_bas + rect.hauteur <= self.HAUTEUR:
                    rect.x = 0
                    rect.y = y_bas
                    etageres.append([y_bas, rect.hauteur, rect.largeur, [rect]])
                    
                    dfs(profondeur + 1)
                    
                    # Annuler
                    etageres.pop()
                    rect.x = -1
                    rect.y = -1
            
            # Restaurer les dimensions originales
            rect.largeur = largeur_originale
            rect.hauteur = hauteur_originale
        
        dfs(0)
        
        # Restaurer la meilleure solution trouvée
        if self.meilleure_solution:
            for i, r in enumerate(self.rectangles):
                r.x, r.y = self.meilleure_solution[i]
                r.largeur, r.hauteur = self.meilleure_solution_dimensions[i]
        else:
            # Aucune solution trouvée, restaurer les dimensions originales
            for i, r in enumerate(self.rectangles):
                r.largeur, r.hauteur = dimensions_originales[i]
        
        return self.rectangles



        
    # ========== AFFICHAGE ==========
    def afficher(self):
        """Affiche tous les rectangles avec leur position"""
        print(f"\nConteneur {self.LARGEUR} x {self.HAUTEUR}")
        print("-" * 40)
        for i, r in enumerate(self.rectangles):
            if r.x >= 0:
                print(f"Rect {i+1}: {r.largeur}x{r.hauteur} → ({r.x}, {r.y})")
            else:
                print(f"Rect {i+1}: {r.largeur}x{r.hauteur} → NON PLACÉ")


if __name__ == "__main__":
	# Création des rectangles
	r1 = Rectangle(4, 5)
	r2 = Rectangle(3, 4)
	r3 = Rectangle(2, 3)
	r4 = Rectangle(5, 2)
	r5 = Rectangle(1, 6)

	# Packing
	packing = Packing2D([r1, r2, r3, r4, r5], 10, 10)

	print("=== NFDH ===")
	packing.nfdh()
	packing.afficher()

	print("\n=== FFDH ===")
	packing.ffdh()
	packing.afficher()

	print("\n=== BFDH ===")
	packing.bfdh()
	packing.afficher()

	print("\n=== BRUTE FORCE (optimal) ===")
	packing.brute_force()
	packing.afficher()