texte = "Bonjour tout le monde, voici un petit texte pour tester !"
texte = texte.lower()

compteur = {}
for lettre in texte:
    if lettre.isalpha():
        if lettre in compteur:
            compteur[lettre] += 1
        else:
            compteur[lettre] = 1

lettres_triees = sorted(compteur.items(), key=lambda item: item[1], reverse=True)

for lettre, nb in lettres_triees[:5]:
    barre = "■" * nb
    print(f"{lettre} {barre}")