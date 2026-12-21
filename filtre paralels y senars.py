numeros=[12,7,5,20,33,8,14,9]
pt=0
for i in range(8):
    if numeros [i]%2==0:
        print("Parell trobat:", numeros[i])
        
        pt+=numeros[i]

print("la suma dels parells es:", pt)
sn=[]
for i in range(8):
    if numeros [i]%2!=0:
        
        sn.append (numeros[i])

print("Total de numeros senars:", len(sn))
    
