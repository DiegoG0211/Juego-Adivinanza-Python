

import random


numero_secreto = random.randint(1, 101)
adivinado = False

print("¡BIENVENIDOS AL JUEGO DE NUMEROS!")

while not adivinado:
    entrada = input("Adivina un numero entre 1 y 100: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("GANASTE GENIA.")
        adivinado = True
    elif numero < numero_secreto:
        print("ES MAS GRANDE.")
    else: # numero > numero_secreto
        print("ES MAS CHICO.") 
        