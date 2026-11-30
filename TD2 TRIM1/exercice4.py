# EXERCICE 4
while True:
    n = int(input("Saisir un entier : "))

    F0 = 0
    F1 = 1

    if n < 0:
        print("L'entier ne peut pas etre negatif")
        continue

    print(F0, F1, end=" ")

    for i in range(2, n+1):
        F = F0 + F1
        print(F, end=" ")
        F0 = F1
        F1 = F

    print()

    choix = input("Continuez ? (oui ou non) : ")

    if choix == "oui":
        continue
    else:
        break
