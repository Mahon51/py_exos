def recherche_dichotomique(tableau, cible):
    tableau = sorted(tableau)
    gauche = 0
    droite = len(tableau) - 1

    while gauche <= droite:
        milieu = (gauche + droite) // 2
        valeur_milieu = tableau[milieu]

        if valeur_milieu == cible:
            return milieu 
        elif valeur_milieu < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1

    return -1


# Exemple, en cherchant 13
nombres = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
index = recherche_dichotomique(nombres, 13)

print("trouvé :", index)