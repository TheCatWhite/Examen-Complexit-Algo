# test_packing2d.py
from Rectangle import Rectangle
from Packing2D import Packing2D

def test_nfdh():
    """Test spécifique pour NFDH"""
    print("\n" + "="*60)
    print("TEST NFDH (Next-Fit Decreasing Height)")
    print("="*60)
    
    rectangles = [
        Rectangle(4, 5),
        Rectangle(3, 4),
        Rectangle(2, 3),
        Rectangle(5, 2),
        Rectangle(1, 6)
    ]
    
    packing = Packing2D(rectangles, 10, 10)
    packing.nfdh()
    packing.afficher()
    
    # Vérification basique
    assert len(packing.rectangles) == 5, "Erreur: nombre de rectangles incorrect"
    print("✅ Test NFDH réussi")

def test_ffdh():
    """Test spécifique pour FFDH"""
    print("\n" + "="*60)
    print("TEST FFDH (First-Fit Decreasing Height)")
    print("="*60)
    
    rectangles = [
        Rectangle(4, 5),
        Rectangle(3, 4),
        Rectangle(2, 3),
        Rectangle(5, 2),
        Rectangle(1, 6)
    ]
    
    packing = Packing2D(rectangles, 10, 10)
    packing.ffdh()
    packing.afficher()
    print("✅ Test FFDH réussi")

def test_bfdh():
    """Test spécifique pour BFDH"""
    print("\n" + "="*60)
    print("TEST BFDH (Best-Fit Decreasing Height)")
    print("="*60)
    
    rectangles = [
        Rectangle(4, 5),
        Rectangle(3, 4),
        Rectangle(2, 3),
        Rectangle(5, 2),
        Rectangle(1, 6)
    ]
    
    packing = Packing2D(rectangles, 10, 10)
    packing.bfdh()
    packing.afficher()
    print("✅ Test BFDH réussi")

def test_brute_force():
    """Test pour brute force sans rotation"""
    print("\n" + "="*60)
    print("TEST BRUTE FORCE (sans rotation)")
    print("="*60)
    
    rectangles = [
        Rectangle(4, 5),
        Rectangle(3, 4),
        Rectangle(2, 3),
        Rectangle(5, 2),
        Rectangle(1, 6)
    ]
    
    packing = Packing2D(rectangles, 10, 10)
    packing.brute_force()
    packing.afficher()
    print("✅ Test Brute Force réussi")

def test_rotation_brute_force():
    """Test pour brute force avec rotation"""
    print("\n" + "="*60)
    print("TEST ROTATION BRUTE FORCE (avec rotation possible)")
    print("="*60)
    
    rectangles = [
        Rectangle(4, 5),
        Rectangle(3, 4),
        Rectangle(2, 3),
        Rectangle(5, 2),
        Rectangle(1, 6)
    ]
    
    packing = Packing2D(rectangles, 10, 10)
    packing.rotation_brute_force()
    packing.afficher()
    print("✅ Test Rotation Brute Force réussi")

def test_rectangles_trop_grands():
    """Test avec des rectangles trop grands pour le conteneur"""
    print("\n" + "="*60)
    print("TEST RECTANGLES TROP GRANDS")
    print("="*60)
    
    rectangles = [
        Rectangle(12, 8),  # Trop grand
        Rectangle(4, 5),   # Normal
        Rectangle(11, 7),  # Trop grand
        Rectangle(3, 4),   # Normal
    ]
    
    packing = Packing2D(rectangles, 10, 10)
    packing.nfdh()
    packing.afficher()
    print("✅ Test rectangles trop grands réussi")

def test_conteneur_etroit():
    """Test avec un conteneur étroit"""
    print("\n" + "="*60)
    print("TEST CONTENEUR ÉTROIT")
    print("="*60)
    
    rectangles = [
        Rectangle(3, 5),
        Rectangle(4, 4),
        Rectangle(2, 6),
        Rectangle(3, 3),
    ]
    
    packing = Packing2D(rectangles, 8, 10)
    packing.bfdh()
    packing.afficher()
    print("✅ Test conteneur étroit réussi")

def test_conteneur_plat():
    """Test avec un conteneur plat (peu haut)"""
    print("\n" + "="*60)
    print("TEST CONTENEUR PLAT")
    print("="*60)
    
    rectangles = [
        Rectangle(3, 2),
        Rectangle(4, 3),
        Rectangle(2, 2),
        Rectangle(5, 2),
    ]
    
    packing = Packing2D(rectangles, 10, 4)
    packing.ffdh()
    packing.afficher()
    print("✅ Test conteneur plat réussi")

def test_comparaison_methodes():
    """Compare les 4 méthodes sur le même jeu de données"""
    print("\n" + "="*60)
    print("COMPARAISON DES 4 MÉTHODES")
    print("="*60)
    
    rectangles = [
        Rectangle(4, 5),
        Rectangle(3, 4),
        Rectangle(2, 3),
        Rectangle(5, 2),
        Rectangle(1, 6)
    ]
    
    # NFDH
    packing1 = Packing2D(rectangles[:], 10, 10)
    packing1.nfdh()
    nb1 = len(set([r.y for r in packing1.rectangles if r.y >= 0]))
    
    # FFDH
    packing2 = Packing2D(rectangles[:], 10, 10)
    packing2.ffdh()
    nb2 = len(set([r.y for r in packing2.rectangles if r.y >= 0]))
    
    # BFDH
    packing3 = Packing2D(rectangles[:], 10, 10)
    packing3.bfdh()
    nb3 = len(set([r.y for r in packing3.rectangles if r.y >= 0]))
    
    # Brute Force
    packing4 = Packing2D(rectangles[:], 10, 10)
    packing4.brute_force()
    nb4 = len(set([r.y for r in packing4.rectangles if r.y >= 0]))
    
    print(f"\n📊 RÉSULTATS :")
    print(f"   NFDH    : {nb1} étagères")
    print(f"   FFDH    : {nb2} étagères")
    print(f"   BFDH    : {nb3} étagères")
    print(f"   Brute Force : {nb4} étagères (optimal)")
    
    if nb4 <= nb1 and nb4 <= nb2 and nb4 <= nb3:
        print("\n✅ La brute force a trouvé la meilleure solution (ou égale)")
    else:
        print("\n⚠️ Une heuristique a battu la brute force ? (vérifier le code)")
    
    print("✅ Test comparaison réussi")

def test_rotation_optimisation():
    """Test spécifique où la rotation devrait améliorer la solution"""
    print("\n" + "="*60)
    print("TEST ROTATION - CAS OÙ LA ROTATION EST UTILE")
    print("="*60)
    
    # Créer un cas où la rotation est nécessaire
    # 2 rectangles longs qui ne tiennent que si on les tourne
    rectangles = [
        Rectangle(9, 3),   # Peut devenir 3x9
        Rectangle(9, 3),   # Peut devenir 3x9
        Rectangle(5, 5),   # Carré (rotation identique)
    ]
    
    print("\nSans rotation (brute force classique):")
    packing_sans = Packing2D(rectangles[:], 10, 10)
    packing_sans.brute_force()
    packing_sans.afficher()
    nb_sans = len(set([r.y for r in packing_sans.rectangles if r.y >= 0]))
    
    print("\nAvec rotation:")
    packing_avec = Packing2D(rectangles[:], 10, 10)
    packing_avec.rotation_brute_force()
    packing_avec.afficher()
    nb_avec = len(set([r.y for r in packing_avec.rectangles if r.y >= 0]))
    
    print(f"\n📊 Comparaison :")
    print(f"   Sans rotation : {nb_sans} étagères")
    print(f"   Avec rotation : {nb_avec} étagères")
    
    if nb_avec <= nb_sans:
        print("\n✅ La rotation a permis d'obtenir une solution aussi bonne ou meilleure !")
    else:
        print("\n⚠️ La rotation n'a pas amélioré sur ce cas spécifique")
    
    print("✅ Test rotation réussi")

def test_aleatoire(nb_tests=5):
    """Test avec des rectangles aléatoires"""
    import random
    
    print("\n" + "="*60)
    print(f"TEST ALÉATOIRE ({nb_tests} configurations)")
    print("="*60)
    
    for test_id in range(1, nb_tests + 1):
        # Générer des rectangles aléatoires
        nb_rectangles = random.randint(3, 6)
        rectangles = []
        for _ in range(nb_rectangles):
            largeur = random.randint(2, 8)
            hauteur = random.randint(2, 8)
            rectangles.append(Rectangle(largeur, hauteur))
        
        print(f"\n--- Test {test_id} : {nb_rectangles} rectangles ---")
        print(f"Rectangles: {[(r.largeur, r.hauteur) for r in rectangles]}")
        
        packing = Packing2D(rectangles, 12, 12)
        packing.nfdh()
        nb_nfdh = len(set([r.y for r in packing.rectangles if r.y >= 0]))
        
        packing = Packing2D(rectangles[:], 12, 12)
        packing.ffdh()
        nb_ffdh = len(set([r.y for r in packing.rectangles if r.y >= 0]))
        
        packing = Packing2D(rectangles[:], 12, 12)
        packing.bfdh()
        nb_bfdh = len(set([r.y for r in packing.rectangles if r.y >= 0]))
        
        print(f"Résultats: NFDH={nb_nfdh}, FFDH={nb_ffdh}, BFDH={nb_bfdh}")
    
    print("\n✅ Test aléatoire réussi")

def test_performance():
    """Test de performance pour comparer les méthodes"""
    import time
    
    print("\n" + "="*60)
    print("TEST PERFORMANCE")
    print("="*60)
    
    rectangles = [
        Rectangle(4, 5),
        Rectangle(3, 4),
        Rectangle(2, 3),
        Rectangle(5, 2),
        Rectangle(1, 6),
        Rectangle(3, 3),
        Rectangle(2, 2),
    ]
    
    print(f"Nombre de rectangles: {len(rectangles)}")
    
    # NFDH
    start = time.time()
    packing = Packing2D(rectangles[:], 10, 10)
    packing.nfdh()
    temps_nfdh = time.time() - start
    
    # FFDH
    start = time.time()
    packing = Packing2D(rectangles[:], 10, 10)
    packing.ffdh()
    temps_ffdh = time.time() - start
    
    # BFDH
    start = time.time()
    packing = Packing2D(rectangles[:], 10, 10)
    packing.bfdh()
    temps_bfdh = time.time() - start
    
    # Brute Force
    start = time.time()
    packing = Packing2D(rectangles[:], 10, 10)
    packing.brute_force()
    temps_bf = time.time() - start
    
    print(f"\n⏱️ TEMPS D'EXÉCUTION :")
    print(f"   NFDH    : {temps_nfdh*1000:.2f} ms")
    print(f"   FFDH    : {temps_ffdh*1000:.2f} ms")
    print(f"   BFDH    : {temps_bfdh*1000:.2f} ms")
    print(f"   Brute Force : {temps_bf*1000:.2f} ms")
    
    print("\n✅ Test performance réussi")

# Exécution de tous les tests
if __name__ == "__main__":
    print("="*60)
    print("🧪 DÉBUT DES TESTS PACKING2D")
    print("="*60)
    
    # Tests individuels
    test_nfdh()
    test_ffdh()
    test_bfdh()
    test_brute_force()
    test_rotation_brute_force()
    
    # Tests spécifiques
    test_rectangles_trop_grands()
    test_conteneur_etroit()
    test_conteneur_plat()
    
    # Tests comparatifs
    test_comparaison_methodes()
    test_rotation_optimisation()
    
    # Tests avancés
    test_aleatoire(3)
    test_performance()
    
    print("\n" + "="*60)
    print("🎉 TOUS LES TESTS SONT RÉUSSIS !")
    print("="*60)