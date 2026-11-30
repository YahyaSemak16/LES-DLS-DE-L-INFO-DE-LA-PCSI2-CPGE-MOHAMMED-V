# EXERCICE 5
continuer = True

while continuer:
    n = int(input("Saisir un nombre n : "))

    if n < 2:
        print("Il n'existe aucun nombre premier inferieur ou egal a", n)
        continue

    total = 0

    for j in range(2, n+1):
        premier = True

        for i in range(2, j):
            if j % i == 0:
                premier = False
                break

        if premier:
            print(j, end=" ")
            total = total + 1

    print()
    print(f"Le nombre total de nombres premiers est : {total}")

    choix = input("Continuez ? (oui ou non) : ")

    if choix == "oui":
        continue
    else:
        print("Fin de programme")
        continuer = False