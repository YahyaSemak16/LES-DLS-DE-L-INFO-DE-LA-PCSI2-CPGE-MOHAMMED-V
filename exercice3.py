
continuer = True

while continuer:
    n = int(input("Ecrire un nombre entier positif n : "))

    if n < 0:
        print("n doit etre positif ou nul")
        continue

    k = int(input(f"Ecrire un nombre entier positif k (entre 0 et {n}) : "))

    if k < 0:
        print(f"Le nombre {k} est negatif")
        continue
    elif k > n:
        print(f"Le nombre {k} est superieur a {n}")
        continue

    Fn = 1
    for i in range(1, n+1):
        Fn = Fn * i

    Fk = 1
    for i in range(1, k+1):
        Fk = Fk * i

    diff = n-k
    Fdiff = 1
    for i in range(1, diff+1):
        Fdiff = Fdiff * i

    C = Fn / (Fk * Fdiff)

    print(f"C({n},{k}) = {int(C)}")

    choix = input("Vous voulez continuer ? (oui ou non) : ")

    if choix == "oui":
        continuer = True
    elif choix == "non":
        continuer = False
        print("Fin de programme")
    else:
        print("Choix invalide, le programme va continuer")
        continuer = True
