def crear_jugador():
    jugador = {}
    jugador["id"]     = int(input("Ingrese el ID del jugador: "))
    jugador["nombre"] = input("Ingrese el nombre del jugador: ")
    jugador["pais"]   = input("Ingrese el país del jugador: ")
    jugador["edad"]   = int(input("Ingrese la edad del jugador: "))

    jugador["partidos_ganados"] = []
    numero_torneos = int(input("¿Cuántos torneos registrar? "))
    for i in range(numero_torneos):
        partidos = int(input(f"  Partidos ganados torneo {i + 1}: "))
        jugador["partidos_ganados"].append(partidos)

    estado = input("Estado (ACTIVO/LESIONADO): ").upper()
    while estado not in ["ACTIVO", "LESIONADO"]:
        print("Estado inválido.")
        estado = input("Estado (ACTIVO/LESIONADO): ").upper()
    jugador["estado"] = estado

    return jugador


def crear_lista_jugadores():
    jugadores_tenis = []
    for _ in range(10):
        jugador = crear_jugador()
        jugadores_tenis.append(jugador)
    return jugadores_tenis


def mostrar_jugadores(jugadores):
    if not jugadores:
        print("No hay jugadores registrados.")
        return
    for jugador in jugadores:
        print(f"ID: {jugador['id']} | Nombre: {jugador['nombre']} | "
              f"País: {jugador['pais']} | Edad: {jugador['edad']} | "
              f"Partidos ganados: {jugador['partidos_ganados']} | "
              f"Estado: {jugador['estado']}")


def obtener_total_partidos(jugador):
    return sum(jugador["partidos_ganados"])


def agregar_jugador(jugadores):
    jugador = crear_jugador()
    jugadores.append(jugador)
    print(f"✅ Jugador '{jugador['nombre']}' agregado al final.")


def insertar_jugador(jugadores):
    mostrar_jugadores(jugadores)
    posicion = int(input(f"\n¿En qué posición insertar? (0 - {len(jugadores)}): "))
    if 0 <= posicion <= len(jugadores):
        jugador = crear_jugador()
        jugadores.insert(posicion, jugador)
        print(f"✅ Jugador '{jugador['nombre']}' insertado en posición {posicion}.")
    else:
        print("Posición inválida. ❌")


def eliminar_por_nombre(jugadores):
    mostrar_jugadores(jugadores)
    nombre = input("\nIngrese el nombre del jugador a eliminar: ")
    for jugador in jugadores:
        if jugador["nombre"] == nombre:
            jugadores.remove(jugador)
            print(f"✅ Jugador '{nombre}' eliminado.")
            return
    print(f"Jugador '{nombre}' no encontrado. ❌")


def eliminar_ultimo(jugadores):
    if jugadores:
        eliminado = jugadores.pop()
        print(f"✅ Último jugador eliminado: '{eliminado['nombre']}'")
    else:
        print("No hay jugadores para eliminar. ❌")


def ordenar_jugadores(jugadores):
    jugadores.sort(key=obtener_total_partidos)
    print("✅ Jugadores ordenados por partidos ganados (menor a mayor):")
    mostrar_jugadores(jugadores)