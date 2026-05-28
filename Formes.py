import math

class Rectangle:
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur
        self.x = -1
        self.y = -1
        self.rotation = 0  # 0 ou 90 degrés
    
    def pivoter(self):
        """Rotation de 90 degrés"""
        self.largeur, self.hauteur = self.hauteur, self.largeur
        self.rotation = (self.rotation + 90) % 180
    
    def get_largeur(self):
        return self.largeur
    
    def get_hauteur(self):
        return self.hauteur
    
    def get_type(self):
        return "rectangle"


class Cercle:
    def __init__(self, rayon):
        self.rayon = rayon
        self.x = -1
        self.y = -1
        self.rotation = 0  # Pas de rotation pour un cercle
    
    def get_largeur(self):
        return 2 * self.rayon
    
    def get_hauteur(self):
        return 2 * self.rayon
    
    def get_type(self):
        return "cercle"


class Triangle:
    def __init__(self, base):
        """Triangle isocèle avec base donnée, hauteur = base * √3/2"""
        self.base = base
        self.hauteur_triangle = base * math.sqrt(3) / 2  # Triangle équilatéral
        self.x = -1
        self.y = -1
        self.rotation = 0  # 0, 90 ou 180 degrés
    
    def pivoter(self):
        """Rotation de 90 degrés"""
        self.rotation = (self.rotation + 90) % 180
    
    def get_largeur(self):
        if self.rotation % 180 == 0:
            return self.base
        else:
            return self.hauteur_triangle
    
    def get_hauteur(self):
        if self.rotation % 180 == 0:
            return self.hauteur_triangle
        else:
            return self.base
    
    def get_type(self):
        return "triangle"