# EAAP
# E15
print("\n --- PROGRAMA 15 : Numeros primos")
#pedimos el numero
numero=int(input("Ingrese un numero: "))
#creamos una variable para contar los divisores
divisores=0
#usamos for para ver sus divisores
for i in range(1,numero+1):
    if numero%i==0:
        divisores+=1
#verificamos si teiene mas de dos divisores
if divisores>2:
    print("El numero no es primo")
else:
    print("El numero es primo")