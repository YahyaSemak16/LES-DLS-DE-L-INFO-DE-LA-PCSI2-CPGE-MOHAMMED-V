repeter = True
while repeter:
    n = int(input("Écrivez un entier positif : "))
    if n < 0:
        print("Veuillez saisir un entier positif (n >= 0).")
    else:
        repeter = False

P = 1
for i in range(1, n + 1):
    P = P * (i ** 2)

F = 1
for i in range(1, n + 1):
    F = F * i

F_carre = F ** 2

print(f"Le produit des carrés des entiers est égal à : {P}")
print(f"Le carré de la factorielle est égal à : {F_carre}")

if F_carre == P:
    print("Ils sont égaux !")
else:
    print("Ils sont différents.")