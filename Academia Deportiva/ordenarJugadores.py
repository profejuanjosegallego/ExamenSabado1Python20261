def total_partidos_ganados(jugador):
    total = 0
    for partidos in jugador["partidosGanados"]:
        total = total + partidos
    return total


# Funcion que ordena jugadores por total de partidos ganados de menor a mayor
def ordenar_jugadores(jugadores):
    jugadores.sort(key=total_partidos_ganados)
    print("\nJugadores ordenados de menor a mayor partidos ganados.")
