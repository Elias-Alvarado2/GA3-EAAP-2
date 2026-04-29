# EAAP
# E10
print("\n --- PROGRAMA 10 : Ingreso de inversion")
#pedimos el monto a invertir
monto=float(input("Ingrese el monto a invertir: "))
#pedimos el interes anual
interes=float(input("Ingrese el interes anual (en porcentaje): "))
#pedimos el numero de años
años=int(input("Ingrese el numero de años: "))
#calculamos 
for i in range(años):
    monto=monto+(monto*interes/100)
#imprimimos el resultado
print("El monto final es de: ", monto)