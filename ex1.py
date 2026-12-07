import random


def jouer():
    secret = random.randint(1, 100)
    essais = 0

    print("Devinez le nombre")

    while True:
        saisie = input("Votre proposition : ").strip()

        try:
            proposition = int(saisie)
        except ValueError:
            print("Entrez un nombre entier valide.")
            continue

        essais += 1

        if proposition < secret:
            print("plus")
        elif proposition > secret:
            print("moins")
        else:
            print(f"Vous avez trouvé {secret} en {essais} essai(s).")
            break


if __name__ == "__main__":
    jouer()