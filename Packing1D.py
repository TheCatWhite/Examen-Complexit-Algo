from Bac import Bac

class Packing1D:
    def __init__(self, capacite):
        self.capacite = capacite
        self.bacs = []
    
    def first_fit(self, objets):
        self.bacs = []
        for objet in objets:
            place = False
            for bac in self.bacs:
                if bac.espace_restant >= objet:
                    bac.objets.append(objet)
                    bac.espace_restant -= objet
                    place = True
                    break
            if not place:
                nouveau_bac = Bac(self.capacite)
                nouveau_bac.objets.append(objet)
                nouveau_bac.espace_restant -= objet
                self.bacs.append(nouveau_bac)
        return self.bacs  
    
    def best_fit(self, objets):
        self.bacs = []
        for objet in objets:
            meilleur_bac = None
            min_espace = self.capacite + 1
            for bac in self.bacs:
                if bac.espace_restant >= objet:
                    espace_apres = bac.espace_restant - objet
                    if espace_apres < min_espace:
                        min_espace = espace_apres
                        meilleur_bac = bac
            if meilleur_bac is not None:
                meilleur_bac.objets.append(objet)
                meilleur_bac.espace_restant -= objet
            else:
                nouveau_bac = Bac(self.capacite)
                nouveau_bac.objets.append(objet)
                nouveau_bac.espace_restant -= objet
                self.bacs.append(nouveau_bac)
        return self.bacs
    
    def worst_fit(self, objets):
        self.bacs = []
        for objet in objets:
            pire_bac = None
            max_espace = -1
            for bac in self.bacs:
                if bac.espace_restant >= objet:
                    espace_apres = bac.espace_restant - objet
                    if espace_apres > max_espace:
                        max_espace = espace_apres
                        pire_bac = bac
            if pire_bac is not None:
                pire_bac.objets.append(objet)
                pire_bac.espace_restant -= objet
            else:
                nouveau_bac = Bac(self.capacite)
                nouveau_bac.objets.append(objet)
                nouveau_bac.espace_restant -= objet
                self.bacs.append(nouveau_bac)
        return self.bacs
    
    def brute_force(self, objets):
        self.meilleure_solution = []
        bacs_actuels = []
        
        def chercher(index):
            if index == len(objets):
                if not self.meilleure_solution or len(bacs_actuels) < len(self.meilleure_solution):
                    self.meilleure_solution = [bac.copy() for bac in bacs_actuels]
                return
            
            objet_courant = objets[index]
            for bac in bacs_actuels:
                if sum(bac) + objet_courant <= self.capacite:
                    bac.append(objet_courant)
                    chercher(index + 1) 
                    bac.pop()
            
            bacs_actuels.append([objet_courant])
            chercher(index + 1)
            bacs_actuels.pop()
        
        chercher(0)
        return self.meilleure_solution
    
    def afficher_resultat(self):
        print("Nombre de bacs utilisés =", len(self.bacs))
        for i, bac in enumerate(self.bacs, start=1):
            print(f"Bac {i} -> objets: {bac.objets}, espace restant: {bac.espace_restant}")
