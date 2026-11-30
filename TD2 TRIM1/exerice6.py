# EXERCICE 6
n = int(input("Saisir un nombre decimal : "))
binaire = ""

if n == 0:
    binaire = "0"

while n > 0:
    r = n % 2
    binaire = str(r) + binaire
    n = n // 2

print("L'equivalent binaire est :", binaire)