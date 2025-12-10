#1. Crea un programa que de acuerdo a una lista de números realice la suma de los cuadrados de los números pares y la suma de los cubos de los números impares y realiza la operación final utilizando una tercera función que recibe la lista, la función de suma de cuadrados y la de cubos. 

def suma_cuadrados_pares(numeros):
    suma = 0
    for num in numeros:
        if num % 2 == 0:
            suma += num ** 2
    return suma

def suma_cubos_impares(numeros):
    suma = 0
    for num in numeros:
        if num % 2 != 0:
            suma += num ** 3
    return suma

def operacion_final(numeros, func_cuadrados, func_cubos):
    suma_pares = func_cuadrados(numeros)
    suma_impares = func_cubos(numeros)
    return suma_pares + suma_impares

# Ejemplo de uso
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
resultado_suma_pares = suma_cuadrados_pares(numeros)
resultado_suma_impares = suma_cubos_impares(numeros)
resultado_final = operacion_final(numeros, suma_cuadrados_pares, suma_cubos_impares)

print(f"suma de cuadrados de numeros pares: {resultado_suma_pares}")
print(f"Suma de cubos de numeros impares: {resultado_suma_impares}")
print(f"El resultado de la operación final es: {resultado_final}")
