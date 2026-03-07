import random

def registrar_partidos(lista_jugadores):
    for jugador in lista_jugadores:
        #son 5 compeonatos
        for _ in range(5): 
            # este es el numero aleatorio
            victoria_azar = random.randint(0, 10)
            # se asocia al jugador
            jugador["partidos_ganados"].append(victoria_azar)
            