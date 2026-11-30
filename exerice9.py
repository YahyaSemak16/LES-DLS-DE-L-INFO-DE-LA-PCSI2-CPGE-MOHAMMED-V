
n = int(input("Ecris un nombre assez grand : "))
continuer=True
while continuer:
    F = 1
    S = 1

    for i in range(1, n+1):
        F = F * i
        S = S + 1/F

    print(f"L'approximation de e est {S}")
    choix=input("tu voulais refaire?(oui ou non): ")
    if choix=="oui":
        continuer=True
    elif choix=="non":
        continuer=False
        print("fin de programme")
    else:
        print("ce n'est pas parmis les choix")
        continuer=False
