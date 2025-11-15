import random

#Función que genera número aleatorio del 1 al 100
def generar_numero():
    return random.randint(1,100)

#Función que inicia el juego
def generar_juego():
    print("¡Bienvenido al juego de la adivinanza!")
    print("Estoy pensando en un número entre el 1 y el 100")
    numero_secreto=generar_numero()
    intentos = 0
    intentos_maximos=8
    adivinado = False
    print("Tienes", intentos_maximos, "intentos para adivinar el número")

    while not adivinado and intentos < intentos_maximos:
        numero_intentado = input("Adivina el número: ")
        while numero_intentado.isdigit() != True:
            print("Digita un número válido.")
            numero_intentado = input("Adivina el número: ")
        numero_intentado=int(numero_intentado)
        intentos = intentos+1
        if numero_intentado == numero_secreto:
            print("¡Felicidades! Adivinaste el número", numero_secreto, "en", intentos, "intentos.")
            adivinado = True
        elif intentos == intentos_maximos:
            print("Número incorrecto. ¡Intenos agotados!")
            print("El número secreto era:", numero_secreto)
        elif numero_intentado < numero_secreto:
            print("¡Incorrecto!. El número secreto es mayor. Te quedan", intentos_maximos - intentos, "intentos. Inténtalo de nuevo.")
        else:
            print("¡Incorrecto!. El número secreto es menor. Te quedan", intentos_maximos - intentos, "intentos. Inténtalo de nuevo.")
    print("¡Juego terminado!")

generar_juego()