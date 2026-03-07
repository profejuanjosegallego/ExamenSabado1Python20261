def ordenar_jugadores(lista_jugadores):
    lista_jugadores.sort(key=lambda x: sum(x['partidos_ganados']))
    print("\n--- Jugadores ordenados de MENOR a MAYOR victorias ---")
    for jugador in lista_jugadores:
        total = sum(jugador['partidos_ganados'])
        print(f"Jugador: {jugador['nombre']} | Total Victorias: {total}")