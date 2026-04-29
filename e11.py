# EAAP
# E11
print("\n --- PROGRAMA 11 : Triangulo de asteriscos")
#pedimos el numero
numero=int(input("Ingrese un numero: "))
#imprimimos el triangulo
for i in range(numero):
    #añadimos los asteriscos
    for j in range(i+1):
        print("*", end="")
    print()