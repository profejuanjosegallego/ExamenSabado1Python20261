# 1. Primero definimos la función auxiliar (AFUERA del menú)
def calcular_total_ganados(jugador):
    return sum(jugador["partidosGanados"])

# 2. Luego definimos el menú
def mostrar_menu(jugadores):
    while True:
        print("\n--- MENÚ DE GESTIÓN DE TENISTAS ---")
        print("1. Mostrar todos los jugadores")
        print("2. Ordenar jugadores por cantidad de partidos ganados")
        print("3. Salir")
        
        opcion = input("Elige una opción (1-3): ")
        
        if opcion == "1":
            print("\n--- LISTA DE JUGADORES ---")
            for jugador in jugadores:
                print(f"ID: {jugador['id']} | Nombre: {jugador['nombre']} | Estado: {jugador['estado']}")
                
        elif opcion == "2":
            print("\n--- ORDENAR JUGADORES ---")
          
            jugadores.sort(key=calcular_total_ganados)
            
            print("Jugadores ordenados por partidos ganados (de menor a mayor):")
            for jugador in jugadores:
                
                total = calcular_total_ganados(jugador) 
                print(f"ID: {jugador['id']} | Nombre: {jugador['nombre']} | Partidos Ganados: {total}")

        elif opcion == "3":
            print("Saliendo del sistema... ¡Hasta pronto!")
            break 
            
        else:
            print("Opción no válida. Intenta de nuevo.")