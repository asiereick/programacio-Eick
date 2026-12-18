nom=input("nom: ")
cuants=int(input("quantes entrades vols?: "))
preu=float(input("preu per entrada: "))


total=preu*cuants

if cuants>=4:
    print("descompte aplicat!")
    print("Hola", nom, "el total a pagar es", total-5)
else:
    print("Sense descompte")
    print("Hola", nom, "el total a pagar es", total)