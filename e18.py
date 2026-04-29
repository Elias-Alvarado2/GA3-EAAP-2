# EAAP
# E18
import pyfiglet
titulo=pyfiglet.figlet_format("EAAP")
print(titulo)
print("--- PROGRAMA 18 : eco")
#pedimos la palabra
while True:
    #pedimos la palabra
    palabra=input("Ingrese una palabra: ")
    #si ingresa salir sale del bucle
    if palabra=="salir":
        break
    print(palabra)
