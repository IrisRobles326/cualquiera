
def crear_lista_de_tareas():
    """
    Solicita al usuario una lista de tareas hasta que escribe 'fin'
    y luego muestra la cantidad total de tareas ingresadas.
    """
    tareas = []  # Lista para almacenar las tareas
    print("Ingresa tus tareas una por una. Escribe 'fin' cuando hayas terminado.")

    while True:
        tarea = input(f"Tarea {len(tareas) + 1}: ")
        if tarea.lower() == 'fin':  # Convertir a minúsculas para aceptar "Fin", "FIN", etc.
            break  # Salir del bucle si el usuario escribe "fin"
        else:
            tareas.append(tarea)  # Agregar la tarea a la lista

    print("\n---")
    print("¡Lista de tareas finalizada!")