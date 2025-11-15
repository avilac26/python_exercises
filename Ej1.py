import random

#Función que genera número aleatorio del 1 al 100
def generar_numero():
    return random.randint(1,100)

#Función que inicia el juego
def generar_juego():
    print("¡Bienvenido al juego de la adivinanza!")
    print("Estoy pensando en un número entre el 1 y el 100")
    numero_secreto=generar_numero()
    intentos = 1
    adivinado = False

    while adivinado == False:
        numero_intentado = input("Adivina el número: ")
        while numero_intentado.isdigit() != True:
            print("Digita un número válido.")
            numero_intentado = input("Adivina el número: ")
        numero_intentado=int(numero_intentado)
        if numero_intentado == numero_secreto:
            print("¡Felicidades! Adivinaste el número ", numero_secreto, "en", intentos, "intentos.")
            adivinado = True
        elif numero_intentado < numero_secreto:
            intentos = intentos+1
            print("¡Incorrecto!. El número secreto es mayor. Inténtalo de nuevo.")
        else:
            intentos = intentos+1
            print("¡Incorrecto!. El número es menor. Inténtalo de nuevo.")

generar_juego()