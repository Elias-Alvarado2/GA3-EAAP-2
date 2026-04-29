# EAAP
# E9
print("\n --- PROGRAMA 9 : Cuenta regresiva")
#pedimos el numero
numero=int(input("ingrese un numero: "))
#con for bajamos desde el numero hasta 0, con paso -1
for i in range(numero,-1,-1):
    #imprimimos
    if i!=0:
        print(i,", ",end="",sep="")
    else:
        print(i)