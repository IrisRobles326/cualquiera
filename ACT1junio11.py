def mostrar_impares():
    """
    Pide al usuario un número entero positivo y muestra
    todos los números impares desde 1 hasta ese número, separados por comas.
    """
    while True:
        try:
            numero = int(input("Introduce un número entero positivo: "))
            if numero <= 0:
                print("Por favor, introduce un número entero POSITIVO.")
            else:
                break  # Sale del bucle si el número es válido
        except ValueError:
            print("Entrada no válida. Por favor, introduce un número entero.")

    impares = []  # Lista para almacenar los números impares
    for i in range(1, numero + 1):  # Itera desde 1 hasta el número ingresado
        if i % 2 != 0:  # Comprueba si el número es impar (el residuo al dividir por 2 no es 0)
            impares.append(str(i))  # Agrega el número impar a la lista (como cadena)

    # Une todos los números impares de la lista con una coma y un espacio
    print(", ".join(impares))

# Llama a la función para ejecutar el programa
mostrar_impares()