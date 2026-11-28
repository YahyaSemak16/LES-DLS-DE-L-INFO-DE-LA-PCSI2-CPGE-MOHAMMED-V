print("Tapez 1 pour calculer l'inverse d'un nombre")
print("Tapez 2 pour afficher le signe d'un nombre")
print("Tapez 3 pour calculer la puissance 5 d'un nombre")

choix = input("Tapez votre choix (1, 2 ou 3) : ")

if choix=="1" or choix=="2" or choix=="3":
    Nomb = float(input("Saisir un nombre : "))

    if choix == "1":
        if Nomb != 0:
            result = 1 / Nomb
            print(f"L'inverse du nombre donné est : {result}")
        else:
            print("Le calcul de l'inverse d'un nombre nul est impossible.")

    elif choix == "2":
        if Nomb < 0:
            print(f"{Nomb} est un nombre négatif.")
        elif Nomb > 0:
            print(f"{Nomb} est un nombre positif.")
        else:
            print(f"{Nomb} est un nombre nul.")

    elif choix == "3":
        result = Nomb ** 5
        print(f"La puissance 5 de {Nomb} est : {result}")
else:
    print("ERREUR")

