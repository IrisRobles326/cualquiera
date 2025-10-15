

def sistema_votacion_simple():
    """
    Simula un sistema de votación simple donde los usuarios pueden votar
    por las opciones 'A', 'B' o 'C' hasta que decidan no votar más.
    Al final, muestra el recuento de votos para cada opción.
    """
    # Inicialización de contadores para cada opción
    votos_a = 0
    votos_b = 0
    votos_c = 0

    print("--- ¡Bienvenido al sistema de votación! ---")
    print("Opciones disponibles: A, B, C")

    # Bucle principal que se repite mientras el usuario quiera votar (repetitiva)
    while True:
        # Solicitar al usuario si desea votar (secuencial y selectiva)
        respuesta = input("\n¿Desea votar? (S/N): ").strip().upper()

        if respuesta == 'S':
            # Solicitar el voto si el usuario elige votar (secuencial)
            voto = input("Ingrese su voto (A, B o C): ").strip().upper()

            # Estructura selectiva para registrar el voto
            if voto == 'A':
                votos_a += 1
                print("¡Voto por la opción A registrado!")
            elif voto == 'B':
                votos_b += 1
                print("¡Voto por la opción B registrado!")
            elif voto == 'C':
                votos_c += 1
                print("¡Voto por la opción C registrado!")
            else:
                print("Opción de voto inválida. Por favor, elija A, B o C.")
        elif respuesta == 'N':
            # Salir del bucle si el usuario elige no votar (secuencial y selectiva)
            print("Gracias por participar. Terminando el sistema de votación.")
            break  # Rompe el bucle while
        else:
            # Manejo de entrada inválida para la pregunta inicial (selectiva)
            print("Respuesta no válida. Por favor, ingrese 'S' para Sí o 'N' para No.")

    # Mostrar resultados finales (secuencial)
    print("\n--- Resultados de la votación ---")
    print(f"Votos para la opción A: {votos_a}")
    print(f"Votos para la opción B: {votos_b}")
    print(f"Votos para la opción C: {votos_c}")
    print("-----------------------------------")

# Llamar a la función para iniciar el sistema de votación
sistema_votacion_simple()