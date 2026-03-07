def obtener_total_partidos(jugador):
    """Calcula la suma de los partidos ganados en la lista del diccionario."""
    return sum(jugador["partidosGanados"])

def mostrar_jugadores(jugadores):
    """Muestra todos los jugadores registrados de forma formateada."""
    print("\n--- LISTADO DE JUGADORES DE TENIS ---")
    print(f"{'ID':<4} | {'Nombre':<15} | {'País':<10} | {'Edad':<4} | {'Partidos Ganados':<20} | {'Total':<5} | {'Estado':<10}")
    print("-" * 85)
    
    for j in jugadores:
        total = obtener_total_partidos(j)
        # Convertir lista a string para mostrarla
        partidos_str = str(j["partidosGanados"])
        print(f"{j['id']:<4} | {j['nombre']:<15} | {j['pais']:<10} | {j['edad']:<4} | {partidos_str:<20} | {total:<5} | {j['estado']:<10}")

def ordenar_jugadores_por_ganados(jugadores):
    """Ordena los jugadores por la suma total de partidos ganados de menor a mayor."""
    # Usamos sort con una función lambda que use obtener_total_partidos
    jugadores.sort(key=obtener_total_partidos)
    print("\n*** Jugadores ordenados por partidos ganados (Menor a Mayor) ***")
    mostrar_jugadores(jugadores)

def inicializar_jugadores():
    """Crea una lista de 10 diccionarios con la estructura requerida."""
    return [
        {"id": 1, "nombre": "Rafael Nadal", "pais": "España", "edad": 37, "partidosGanados": [22, 14, 30], "estado": "LESIONADO"},
        {"id": 2, "nombre": "Novak Djokovic", "pais": "Serbia", "edad": 36, "partidosGanados": [24, 15, 25], "estado": "ACTIVO"},
        {"id": 3, "nombre": "Carlos Alcaraz", "pais": "España", "edad": 20, "partidosGanados": [5, 10, 15], "estado": "ACTIVO"},
        {"id": 4, "nombre": "Roger Federer", "pais": "Suiza", "edad": 42, "partidosGanados": [20, 10, 5], "estado": "ACTIVO"}, # Mantenemos ACTIVO para el prototipo
        {"id": 5, "nombre": "Daniil Medvedev", "pais": "Rusia", "edad": 28, "partidosGanados": [1, 8, 12], "estado": "ACTIVO"},
        {"id": 6, "nombre": "Jannik Sinner", "pais": "Italia", "edad": 22, "partidosGanados": [2, 12, 18], "estado": "ACTIVO"},
        {"id": 7, "nombre": "Alexander Zverev", "pais": "Alemania", "edad": 26, "partidosGanados": [0, 5, 20], "estado": "LESIONADO"},
        {"id": 8, "nombre": "Holger Rune", "pais": "Dinamarca", "edad": 20, "partidosGanados": [4, 6, 8], "estado": "ACTIVO"},
        {"id": 9, "nombre": "Casper Ruud", "pais": "Noruega", "edad": 25, "partidosGanados": [10, 5, 5], "estado": "ACTIVO"},
        {"id": 10, "nombre": "Stefanos Tsitsipas", "pais": "Grecia", "edad": 25, "partidosGanados": [15, 12, 10], "estado": "ACTIVO"}
    ]
