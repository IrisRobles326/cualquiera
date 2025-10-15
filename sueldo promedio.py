def calcular_promedio_sueldos():
   
    sueldos = []  
    print("--- Ingreso de Sueldos de Operarios ---")
    for i in range(5):
        while True:
            try:
                sueldo = float(input(f"Ingresa el sueldo del operario {i + 1}: "))
                sueldos.append(sueldo)  
                break  
            except ValueError:
                
                print("Entrada no válida. Por favor, ingresa un valor numérico para el sueldo.")

    print("\n--- Resultados ---")

    print(f"Lista de sueldos ingresados: {sueldos}")

    if sueldos:  
        suma_sueldos = sum(sueldos)  
        promedio_sueldos = suma_sueldos / len(sueldos)  
        print(f"El promedio de los sueldos es: ${promedio_sueldos:.2f}") 
    else:
        print("No se ingresaron sueldos para calcular el promedio.")

calcular_promedio_sueldos()