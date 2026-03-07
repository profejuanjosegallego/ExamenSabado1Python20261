from registrarUsuario import registrar_usuario
from iniciarSesion import iniciar_sesion
from crearJugadores import crear_jugadores
from ordenarJugadores import ordenar_jugadores


def calcular_total_partidos(partidos):
    total = 0
    for numero in partidos:
        total = total + numero
    return total


def mostrar_jugadores(jugadores_tenis):
    print("\n--- LISTADO DE JUGADORES DE TENIS ---")
    for jugador in jugadores_tenis:
        total = calcular_total_partidos(jugador["partidosGanados"])
        print(
            f"ID: {jugador['id']} | {jugador['nombre']} | {jugador['pais']} | "
            f"Edad: {jugador['edad']} | Total ganados: {total} | Estado: {jugador['estado']}"
        )
        print("   Detalle -> ", end="")
        for i in range(len(jugador["torneosTemporadas"])):
            torneo = jugador["torneosTemporadas"][i]
            ganados = jugador["partidosGanados"][i]
            if i < len(jugador["torneosTemporadas"]) - 1:
                print(f"{torneo}: {ganados}, ", end="")
            else:
                print(f"{torneo}: {ganados}")


def gestionar_jugadores(jugadores_tenis):
    while True:
        print("\n--- GESTIONAR JUGADORES DE TENIS ---")
        print("1. Mostrar todos los jugadores registrados")
        print("2. Ordenar jugadores por partidos ganados (menor a mayor)")
        print("3. Volver")

        opcion = input("Seleccione una opcion del menu: ").strip()

        if opcion == "1":
            mostrar_jugadores(jugadores_tenis)
        elif opcion == "2":
            ordenar_jugadores(jugadores_tenis)
            mostrar_jugadores(jugadores_tenis)
        elif opcion == "3":
            break
        else:
            print("Opcion invalida.")


def main():
    print("=== ACADEMIA DEPORTIVA - REGISTRO ===")
    usuarios = []
    usuarios.append(registrar_usuario())

    print("\n=== ACADEMIA DEPORTIVA - LOGIN ===")
    acceso = iniciar_sesion(usuarios)
    if not acceso:
        return

    jugadores_tenis = crear_jugadores()

    while True:
        print("\n=== MENU PRINCIPAL ACADEMIA DEPORTIVA ===")
        print("1. Gestionar jugadores de tenis")
        print("2. Salir")

        opcion = input("Seleccione una opcion del menu: ").strip()
        if opcion == "1":
            gestionar_jugadores(jugadores_tenis)
        elif opcion == "2":
            print("Hasta luego!")
            break
        else:
            print("Opcion invalida.")


main()
