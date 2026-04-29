# EAAP
# E13
print("\n --- PROGRAMA 13 : Piramide de numeros")
numero=int(input("Ingrese un numero:"))
for i in range(1,numero+1,+2):
    for j in range(i,0,-2):
        print(j,end=" ")
    print()