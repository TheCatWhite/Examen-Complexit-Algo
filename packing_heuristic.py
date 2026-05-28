import math

class PackingHeuristic:
    def __init__(self, largeur_conteneur, hauteur_conteneur):
        self.LARGEUR = largeur_conteneur
        self.HAUTEUR = hauteur_conteneur
        self.etageres = []
        
    def reset(self):
        self.etageres = []
        
    def get_hauteur_objet(self, objet):
        return objet.get_hauteur()
        
    def get_largeur_objet(self, objet):
        return objet.get_largeur()
        
    def peut_placer_sur_etagere(self, objet, etagere):
        return (etagere[2] + self.get_largeur_objet(objet) <= self.LARGEUR and 
                etagere[1] >= self.get_hauteur_objet(objet))
        
    def placer_sur_etagere(self, objet, etagere, i):
        objet.x = etagere[2]
        objet.y = etagere[0]
        self.etageres[i][2] += self.get_largeur_objet(objet)
        self.etageres[i][3].append(objet)
        
    def creer_nouvelle_etagere(self, objet):
        y_bas = 0
        for e in self.etageres:
            if e[0] + e[1] > y_bas:
                y_bas = e[0] + e[1]
                
        if y_bas + self.get_hauteur_objet(objet) <= self.HAUTEUR:
            objet.x = 0
            objet.y = y_bas
            self.etageres.append([y_bas, self.get_hauteur_objet(objet), 
                                  self.get_largeur_objet(objet), [objet]])
            return True
        return False
        
    def premier_fit(self, objets):
        self.reset()
        objets.sort(key=lambda o: self.get_hauteur_objet(o), reverse=True)
        
        for objet in objets:
            if (self.get_largeur_objet(objet) > self.LARGEUR or 
                self.get_hauteur_objet(objet) > self.HAUTEUR):
                objet.x = -1
                objet.y = -1
                continue
                
            place = False
            for i in range(len(self.etageres)):
                if self.peut_placer_sur_etagere(objet, self.etageres[i]):
                    self.placer_sur_etagere(objet, self.etageres[i], i)
                    place = True
                    break
                    
            if not place:
                if not self.creer_nouvelle_etagere(objet):
                    objet.x = -1
                    objet.y = -1
                    
        return objets
        
    def meilleur_fit(self, objets):
        self.reset()
        objets.sort(key=lambda o: self.get_hauteur_objet(o), reverse=True)
        
        for objet in objets:
            if (self.get_largeur_objet(objet) > self.LARGEUR or 
                self.get_hauteur_objet(objet) > self.HAUTEUR):
                objet.x = -1
                objet.y = -1
                continue
                
            meilleure_etagere = -1
            meilleur_espace = float('inf')
            
            for i in range(len(self.etageres)):
                if self.peut_placer_sur_etagere(objet, self.etageres[i]):
                    espace_restant = (self.LARGEUR - 
                                     (self.etageres[i][2] + self.get_largeur_objet(objet)))
                    if espace_restant < meilleur_espace:
                        meilleur_espace = espace_restant
                        meilleure_etagere = i
                        
            if meilleure_etagere >= 0:
                self.placer_sur_etagere(objet, self.etageres[meilleure_etagere], meilleure_etagere)
            else:
                if not self.creer_nouvelle_etagere(objet):
                    objet.x = -1
                    objet.y = -1
                    
        return objets
        
    def avec_rotation(self, objets, essayer_rotation=True):
        self.reset()
        
        def hauteur_efficace(o):
            if essayer_rotation and hasattr(o, 'pivoter'):
                return min(o.get_hauteur(), o.get_largeur())
            return o.get_hauteur()
            
        objets.sort(key=hauteur_efficace, reverse=True)
        
        for objet in objets:
            if (self.get_largeur_objet(objet) > self.LARGEUR or 
                self.get_hauteur_objet(objet) > self.HAUTEUR):
                
                if essayer_rotation and hasattr(objet, 'pivoter'):
                    objet.pivoter()
                    if not (self.get_largeur_objet(objet) <= self.LARGEUR and 
                            self.get_hauteur_objet(objet) <= self.HAUTEUR):
                        objet.x = -1
                        objet.y = -1
                        continue
                else:
                    objet.x = -1
                    objet.y = -1
                    continue
                    
            place = False
            for i in range(len(self.etageres)):
                if self.peut_placer_sur_etagere(objet, self.etageres[i]):
                    self.placer_sur_etagere(objet, self.etageres[i], i)
                    place = True
                    break
                    
            if not place:
                if not self.creer_nouvelle_etagere(objet):
                    objet.x = -1
                    objet.y = -1
                    
        return objets