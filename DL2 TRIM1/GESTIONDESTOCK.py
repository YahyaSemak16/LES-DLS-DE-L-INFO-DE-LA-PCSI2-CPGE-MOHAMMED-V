continuer = True

while continuer:
    choix = input("Voulez-vous commencer ? (oui ou non) : ").lower()

    if choix == "oui":
        nom = input("Écris le nom du produit : ")
        UI1 = int(input("Saisir le nombre d'unités disponibles : "))
        UV1 = int(input("Saisir le nombre d'unités vendues : "))

        if UI1 < 0 or UV1 < 0:
            print("Erreur : n'écrivez pas de nombres négatifs.")
            continue

        if UV1 > UI1:
            print("Erreur : le nombre d'unités vendues ne peut pas dépasser le stock initial.")
            continue

        PU1 = float(input("Saisir le prix unitaire de chaque produit : "))
        if PU1 < 0:
            print("Erreur : le prix unitaire ne peut pas être négatif.")
            continue

        stock = UI1 - UV1
        etat_stock = "suffisant" if stock > 5 else "faible"
        CA1 = UV1 * PU1

        print("\n--- Résumé du produit ---")
        print(f"Nom du produit    : {nom}")
        print(f"Stock initial     : {UI1}")
        print(f"Unités vendues    : {UV1}")
        print(f"Stock restant     : {stock} (stock {etat_stock})")
        print(f"Prix unitaire     : {PU1:.2f}")
        print(f"Chiffre d'affaires: {CA1:.2f}\n")

    elif choix == "non":
        continuer = False
        print("Programme terminé.")
    else:
        print("Réponse invalide, veuillez répondre par 'oui' ou 'non'.")
