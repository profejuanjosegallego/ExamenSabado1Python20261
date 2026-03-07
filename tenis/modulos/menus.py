from modulos.jugadores import mostrarJugadores, ordenarJugadoresPorPartidos

def menuJugadores():
    while True:
        print("\n GESTIÓN DE JUGADORES")
        print("  1. Mostrar todos los jugadores")
        print("  2. Ordenar jugadores por partidos ganados")
        print("  3. Volver al menú principal")
        print("=" * 35)

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            mostrarJugadores()
        elif opcion == "2":
            ordenarJugadoresPorPartidos()
        elif opcion == "3":
            break
        else:
            print(" Opción no válida. Intenta de nuevo.")


def menuPrincipal():
    while True:
        print("\n MENÚ PRINCIPAL")
        print("  1. Gestionar jugadores de tenis")
        print("  2. Salir")
        print("=" * 35)

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            menuJugadores()
        elif opcion == "2":
            print("\n ¡Hasta luego! Cerrando el sistema...")
            break
        else:
            print(" Opción no válida. Intenta de nuevo.")
