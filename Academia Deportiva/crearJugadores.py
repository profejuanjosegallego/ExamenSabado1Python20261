import random

def crear_jugador_aleatorio(id_numero, nombre_jugador, torneos_temporadas):
    paises = ["Espana", "Suiza", "Serbia", "Polonia", "Italia", "Noruega", "Estados Unidos"]
    estados = ["ACTIVO", "LESIONADO"]

    jugador = {}
    jugador["id"] = id_numero
    jugador["nombre"] = nombre_jugador
    jugador["pais"] = random.choice(paises)
    jugador["edad"] = random.randint(18, 40)
    jugador["estado"] = random.choice(estados)

    jugador["torneosTemporadas"] = torneos_temporadas.copy()
    jugador["partidosGanados"] = []
    for _ in torneos_temporadas:
        jugador["partidosGanados"].append(random.randint(8, 30))

    return jugador


# Funcion que crea la lista de jugadores de tenis con datos aleatorios
def crear_jugadores():
    torneos_temporadas = []
    torneos_temporadas.append("Temporada 2023")
    torneos_temporadas.append("Temporada 2025")
    torneos_temporadas.insert(1, "Temporada 2024")

    ids_disponibles = []
    for i in range(1, 11):
        ids_disponibles.append(i)

    nombres_disponibles = []
    nombres_disponibles.append("Roger Federer")
    nombres_disponibles.append("Rafael Nadal")
    nombres_disponibles.append("Novak Djokovic")
    nombres_disponibles.append("Carlos Alcaraz")
    nombres_disponibles.append("Iga Swiatek")
    nombres_disponibles.append("Jannik Sinner")
    nombres_disponibles.append("Aryna Sabalenka")
    nombres_disponibles.append("Casper Ruud")
    nombres_disponibles.append("Daniil Medvedev")
    nombres_disponibles.append("Alexander Zverev")

    jugadores_tenis = []
    while len(jugadores_tenis) < 10:
        posicion = random.randint(0, len(ids_disponibles) - 1)
        id_aleatorio_unico = ids_disponibles.pop(posicion)

        posicion_nombre = random.randint(0, len(nombres_disponibles) - 1)
        nombre_unico = nombres_disponibles.pop(posicion_nombre)

        jugador = crear_jugador_aleatorio(id_aleatorio_unico, nombre_unico, torneos_temporadas)
        jugadores_tenis.append(jugador)

    return jugadores_tenis
