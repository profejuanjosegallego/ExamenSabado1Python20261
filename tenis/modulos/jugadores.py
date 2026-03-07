from modulos.datos import jugadoresTenis

def _totalPartidos(jugador):
    return sum(jugador["partidosGanados"])

def mostrarJugadores():
    print("\n LISTADO DE JUGADORES")
    print("=" * 65)

    if len(jugadoresTenis) == 0:
        print("  No hay jugadores registrados.")
        return

    for jugador in jugadoresTenis:
        totalGanados = _totalPartidos(jugador)
        print(f"  ID     : {jugador['id']}")
        print(f"  Nombre : {jugador['nombre']}  |  País: {jugador['pais']}")
        print(f"  Edad   : {jugador['edad']} años  |  Estado: {jugador['estado']}")
        print(f"  Partidos ganados por temporada: {jugador['partidosGanados']}")
        print(f"  Total partidos ganados: {totalGanados}")


def ordenarJugadoresPorPartidos():
    jugadoresTenis.sort(key=lambda jugador: _totalPartidos(jugador))
    print("\n Jugadores ordenados por total de partidos ganados (menor a mayor).")
    mostrarJugadores()



