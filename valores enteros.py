def cargar_y_mostrar_lista():
    numeros = []  
    print("Ingresa números enteros a la lista. Ingresa '0' para finalizar la carga.")

    while True:
        try:
            valor = int(input("Ingresa un número entero: "))
            if valor == 0:
                break  
            else:
                numeros.append(valor)  
        except ValueError:
            print("Entrada no válida. Por favor, ingresa solo números enteros.")

    print("\n--- Carga finalizada ---")
    print(f"El tamaño de la lista es: {len(numeros)} (números ingresados, sin contar el cero de finalización)")
    print(f"La lista completa es: {numeros}")

cargar_y_mostrar_lista()