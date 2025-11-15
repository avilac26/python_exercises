import random

#Función que muestra menú de nivel de dificultad
def dificultad():
    print("Selecciona el nivel de dificultad:")
    print("1. Fácil")
    print("2. Medio")
    print("3. Difícil")
    decision=input("")
    while decision != "1" and decision != "2" and decision != "3":
        decision="2"
    nivel_dificultad = int(decision)
    return nivel_dificultad

#Función que genera la cantidad de intentos según dificultad
def generar_intentos(dificultad):
    if dificultad == 1:
        return 10
    elif dificultad == 2:
        return 7
    else:
        return 5

#Función que genera rango según dificultad
def generar_rango(dificultad):
    if dificultad == 1:
        return (1, 50)
    elif dificultad == 2:
        return (1, 100)
    else:
        return (1, 200)

#Función que genera número aleatorio según dificultad
def generar_numero(rango):
    return random.randint(rango[0], rango[1])
    
#Función que inicia el juego
def generar_juego():
    print("¡Bienvenido al juego de la adivinanza!")
    nivel_dificultad=dificultad()
    rango=generar_rango(nivel_dificultad)
    print("Estoy pensando en un número entre el 1 y el", rango[1])
    numero_secreto=generar_numero(rango)
    intentos = 0
    intentos_maximos=generar_intentos(nivel_dificultad)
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

#Iniciar el juego
generar_juego()