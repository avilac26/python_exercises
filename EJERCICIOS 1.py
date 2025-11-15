#EJERCICIO 1

try:
    num_ent=int(input("Ingrese un número entero " ))
except:
    print("Error: Por favor, ingrese un número entero válido")
if num_ent % 2 == 0:
    print("El número es par")
else:
    print("El número es impar")



#EJERCICIO 2 1era opción no soportada en python compiler
    
numeros=[2, 6, 0, 66, -11, 9, 8, -7, 10, 5]
for numero in numeros:
    print(numero)
numeros_positivos=[]
numeros_negativos=[]
numeros_cero=[]
for numero in numeros:
    if numero > 0:
        print(numero, "es positivo")
        numeros_positivos.append(numero)
    elif numero < 0:
        print(numero, "es negativo")
        numeros_negativos.append(numero)
    else:
        print(numero, "es cero")
        numeros_cero.append(numero)

print("Cantidad de números positivos: ", numeros_positivos.len)
print("Cantidad de números negativos: ", numeros_negativos.len)
print("Cantidad de ceros: ", numeros_cero.len)

#EJERCICIO 2
    
numeros=[2, 6, 0, 66, -11, 9, 8, -7, 10, 5]
for numero in numeros:
    print(numero)
cant_numeros_positivos=0
cant_numeros_negativos=0
cant_numeros_ceros=0
for numero in numeros:
    if numero > 0:
        print(numero, "es positivo")
        cant_numeros_positivos=cant_numeros_positivos+1
    elif numero < 0:
        print(numero, "es negativo")
        cant_numeros_negativos=cant_numeros_negativos+1
    else:
        print(numero, "es cero")
        cant_numeros_ceros=cant_numeros_ceros+1

print("Cantidad de números positivos: ", cant_numeros_positivos)
print("Cantidad de números negativos: ", cant_numeros_negativos)
print("Cantidad de ceros: ", cant_numeros_ceros)



#EJERCICIO 3
numeros=[4, 8, 6, 10]
for numero in numeros:
    print(numero)
suma_numeros=0
for numero in numeros:
    suma_numeros=suma_numeros+numero
print("La suma de los números es: ", suma_numeros)
cant_numeros=0
for numero in numeros:
    cant_numeros=cant_numeros+1
promedio_numeros=int(suma_numeros/cant_numeros)
print("El promedio de los números es: ", promedio_numeros)



#EJERCICIO 4

colores=["negro", "azul", "rojo", "amarillo"]
color_a_buscar=input("Ingrese el color a buscar: ").strip().lower()
if color_a_buscar in colores:
    print("El color", color_a_buscar, "está en la lista.")
else:
    print("El color", color_a_buscar, "no está en la lista.")



#EJERCICIO 5

cadenas=["hola mundo", "liverpool", "hp", "keane"]
print("La lista sin modificar es: ", cadenas)
    
cadenas_mayus=[]

cant_letras=0

for cadena in cadenas:
    cant_letras=len(cadena)
    if cant_letras > 5:
        cadena_mayus=cadena.upper()
        cadenas_mayus.append(cadena_mayus)
    else:
        cadenas_mayus.append(cadena)
print("La lista modificada es: ", cadenas_mayus)

