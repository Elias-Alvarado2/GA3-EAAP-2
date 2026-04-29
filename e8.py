# EAAP
# E8
print("\n --- PROGRAMA 8 : Numeros anteriores impares")
# Pedimos numero
numero = int(input("Ingrese un numero: "))
# Ponemos + 1 para que incluya el número si es impar
for i in range(1, numero + 1):
    if i % 2 != 0:
        # Si al sumar 2 nos pasamos del número, es que NO hay más impares
        if i + 2 > numero:
            print(i)
        else:
            print(i, end=", ")