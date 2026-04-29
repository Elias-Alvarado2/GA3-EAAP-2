# EAAP
# E16
import pyfiglet
titulo=pyfiglet.figlet_format("EAAP")
print(titulo)
print("\n --- PROGRAMA 16 : deletreo de letra alrevez")
#pedimos la palabra
palabra=input("Ingrese una palabra: ")
#deletreamos la palabra alrevez
for i in range(len(palabra)-1,-1,-1):
    print(palabra[i])