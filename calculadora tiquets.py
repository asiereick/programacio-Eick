nom=input("introdueix el teu nom: ")
cuants=int(input("introdueix quants tiquets: "))
preu=float(input("introdueix el preu del tiquet: "))


total=preu*cuants

if cuants>=4:
    print("descompte aplicat!")
    print("Hola", nom, "el total a pagar es", total-5)
else:
    print("Sense descompte")
    print("Hola", nom, "el total a pagar es", total)