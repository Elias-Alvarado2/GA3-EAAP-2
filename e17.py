# EAAP
# E17
import pyfiglet
titulo=pyfiglet.figlet_format("EAAP")
print(titulo)
print("\n --- PROGRAMA 17 : conteo de letra")
#pedimos la palabra
palabra=input("Ingrese una palabra: ")
#pedimos la letra
letra=input("Ingrese una letra: ")
contador=0
#contamos la letra
for i in palabra:
    if i==letra:
        contador+=1
print("La letra aparece", contador, "veces en la palabra", palabra)