def est_valide(positions, ligne, colonne):
    for ligne_precedente in range(ligne):
        col_precedente = positions[ligne_precedente]

        if col_precedente == colonne:
            return False

        if abs(ligne_precedente - ligne) == abs(col_precedente - colonne):
            return False

    return True


def resoudre_n_dames(n, ligne=0, positions=None):
    if positions is None:
        positions = []  # positions[i] = colonne de la dame sur la ligne i

    if ligne == n:
        return positions

    for colonne in range(n):
        if est_valide(positions, ligne, colonne):
            positions.append(colonne)

            resultat = resoudre_n_dames(n, ligne + 1, positions)
            if resultat is not None:
                return resultat

            positions.pop()

    return None


def afficher_plateau(positions, n):
    for ligne in range(n):
        rangee = []
        for colonne in range(n):
            if positions[ligne] == colonne:
                rangee.append("Q")
            else:
                rangee.append(".")
        print(" ".join(rangee))


n = 5
solution = resoudre_n_dames(n)

if solution:
    afficher_plateau(solution, n)
else:
    print("Pas de solution")