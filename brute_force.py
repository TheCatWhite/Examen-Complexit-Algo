import copy
import math
from Formes import Rectangle, Cercle, Triangle

class BruteForcePacking:
    def __init__(self, largeur_conteneur, hauteur_conteneur):
        self.LARGEUR = largeur_conteneur
        self.HAUTEUR = hauteur_conteneur
        self.meilleure_solution = None
        self.meilleur_nb_etageres = float('inf')
        self.meilleur_taux_occupation = 0
        self.nb_combinaisons = 0
        self.objets_originaux = []
    
    def reset(self):
        self.meilleure_solution = None
        self.meilleur_nb_etageres = float('inf')
        self.meilleur_taux_occupation = 0
        self.nb_combinaisons = 0
    
    def get_hauteur_objet(self, objet):
        return objet.get_hauteur()
    
    def get_largeur_objet(self, objet):
        return objet.get_largeur()
    
    def calculer_taux_occupation(self, etageres):
        """Calcule le taux d'occupation du conteneur"""
        surface_totale = self.LARGEUR * self.HAUTEUR
        surface_utilisee = 0
        for e in etageres:
            surface_utilisee += e[1] * e[2]  # hauteur * largeur_utilisee
        return (surface_utilisee / surface_totale) * 100 if surface_totale > 0 else 0
    
    def copier_etageres(self, etageres):
        """Copie profonde des étagères"""
        return [e[:] for e in etageres]
    
    def placement_valide(self, objet, etagere):
        """Vérifie si l'objet peut être placé sur l'étagère"""
        return (etagere[2] + self.get_largeur_objet(objet) <= self.LARGEUR and 
                etagere[1] >= self.get_hauteur_objet(objet))
    
    def placer_sur_etagere(self, objet, etagere):
        """Place l'objet sur l'étagère (sans modifier l'original)"""
        nouvelle_etagere = etagere.copy()
        objet_copy = copy.deepcopy(objet)
        objet_copy.x = nouvelle_etagere[2]
        objet_copy.y = nouvelle_etagere[0]
        nouvelle_etagere[2] += self.get_largeur_objet(objet_copy)
        nouvelle_etagere[3].append(objet_copy)
        return nouvelle_etagere, objet_copy
    
    def creer_nouvelle_etagere(self, objet, etageres):
        """Crée une nouvelle étagère en bas"""
        y_bas = 0
        for e in etageres:
            if e[0] + e[1] > y_bas:
                y_bas = e[0] + e[1]
        
        if y_bas + self.get_hauteur_objet(objet) <= self.HAUTEUR:
            objet_copy = copy.deepcopy(objet)
            objet_copy.x = 0
            objet_copy.y = y_bas
            nouvelle_etagere = [y_bas, self.get_hauteur_objet(objet_copy), 
                               self.get_largeur_objet(objet_copy), [objet_copy]]
            return nouvelle_etagere, objet_copy
        return None, None
    
    def brute_force(self, objets, avec_rotation=True, callback=None):
        """
        Algorithme brute force qui explore TOUTES les possibilités
        
        Args:
            objets: liste des objets à placer
            avec_rotation: si True, essaie toutes les rotations possibles
            callback: fonction appelée pour mettre à jour l'interface (optionnel)
        
        Returns:
            Liste des objets avec leurs positions
        """
        self.reset()
        self.objets_originaux = copy.deepcopy(objets)
        
        # Générer toutes les combinaisons d'orientations
        toutes_orientations = self.generer_orientations(objets, avec_rotation)
        
        # Explorer toutes les permutations et placements
        self.explorer_placements(toutes_orientations, 0, [], callback)
        
        # Restaurer la meilleure solution
        if self.meilleure_solution:
            return self.restaurer_solution(self.meilleure_solution)
        return objets
    
    def generer_orientations(self, objets, avec_rotation):
        """
        Génère toutes les combinaisons d'orientations possibles
        Pour chaque objet, on peut avoir 1 ou 2 orientations
        """
        liste_orientations = []
        
        for obj in objets:
            orientations_objet = []
            
            # Orientation originale
            obj_copy = copy.deepcopy(obj)
            orientations_objet.append(obj_copy)
            
            # Rotation si demandée et si différente
            if avec_rotation and hasattr(obj_copy, 'pivoter'):
                obj_copy2 = copy.deepcopy(obj)
                obj_copy2.pivoter()
                # Éviter les doublons (carrés par exemple)
                if (obj_copy2.get_largeur() != obj_copy.get_largeur() or 
                    obj_copy2.get_hauteur() != obj_copy.get_hauteur()):
                    orientations_objet.append(obj_copy2)
            
            liste_orientations.append(orientations_objet)
        
        return liste_orientations
    
    def explorer_placements(self, orientations, index, etageres, callback):
        """
        Explore récursivement tous les placements possibles
        """
        self.nb_combinaisons += 1
        
        # Mise à jour du callback (pour l'interface)
        if callback and self.nb_combinaisons % 1000 == 0:
            callback(self.nb_combinaisons, len(orientations))
        
        if index == len(orientations):
            # Tous les objets ont été placés
            nb_etageres = len(etageres)
            
            if nb_etageres < self.meilleur_nb_etageres:
                self.meilleur_nb_etageres = nb_etageres
                self.meilleure_solution = self.copier_etageres(etageres)
                self.meilleur_taux_occupation = self.calculer_taux_occupation(etageres)
            elif nb_etageres == self.meilleur_nb_etageres:
                # À égalité, garder celle avec meilleur taux d'occupation
                taux = self.calculer_taux_occupation(etageres)
                if taux > self.meilleur_taux_occupation:
                    self.meilleure_solution = self.copier_etageres(etageres)
                    self.meilleur_taux_occupation = taux
            return
        
        # Pour chaque orientation possible de l'objet courant
        for obj_orientation in orientations[index]:
            
            # Vérifier si l'objet tient dans le conteneur
            if (self.get_largeur_objet(obj_orientation) > self.LARGEUR or 
                self.get_hauteur_objet(obj_orientation) > self.HAUTEUR):
                # Si aucune rotation ne permet de le placer, marquer comme non placé
                if index == len(orientations) - 1:
                    obj_orientation.x = -1
                    obj_orientation.y = -1
                    self.explorer_placements(orientations, index + 1, etageres, callback)
                continue
            
            # ESSAI 1: Placer sur une étagère existante
            for i in range(len(etageres)):
                if self.placement_valide(obj_orientation, etageres[i]):
                    nouvelle_etagere, obj_place = self.placer_sur_etagere(obj_orientation, etageres[i])
                    nouvelles_etageres = self.copier_etageres(etageres)
                    nouvelles_etageres[i] = nouvelle_etagere
                    self.explorer_placements(orientations, index + 1, nouvelles_etageres, callback)
            
            # ESSAI 2: Créer une nouvelle étagère
            nouvelle_etagere, obj_place = self.creer_nouvelle_etagere(obj_orientation, etageres)
            if nouvelle_etagere:
                nouvelles_etageres = self.copier_etageres(etageres)
                nouvelles_etageres.append(nouvelle_etagere)
                self.explorer_placements(orientations, index + 1, nouvelles_etageres, callback)
            else:
                # Ne peut pas être placé du tout
                obj_orientation.x = -1
                obj_orientation.y = -1
                self.explorer_placements(orientations, index + 1, etageres, callback)
    
    def restaurer_solution(self, solution_etageres):
        """Restaurer les positions des objets dans la liste originale"""
        # Créer une liste plate de tous les objets placés
        objets_places = []
        for etagere in solution_etageres:
            objets_places.extend(etagere[3])
        
        # Mettre à jour les positions dans les objets originaux
        # (on garde une copie pour ne pas perdre les dimensions modifiées par rotation)
        resultats = []
        for obj_place in objets_places:
            resultats.append(obj_place)
        
        # Ajouter les objets non placés (s'ils existent)
        return resultats
    
    def get_statistiques(self):
        """Retourne les statistiques de la meilleure solution trouvée"""
        return {
            "nb_etageres": self.meilleur_nb_etageres,
            "taux_occupation": self.meilleur_taux_occupation,
            "nb_combinaisons": self.nb_combinaisons,
            "objets_places": len([o for e in self.meilleure_solution for o in e[3]]) if self.meilleure_solution else 0
        }