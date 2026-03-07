from funcionUno import crear_usuarios
from funcionDos import iniciar_sesion
from funcionTres import crear_jugadores_tenis
from funcionCuatro import registrar_partidos
from funcionCinco import ordenar_jugadores

# Paso 1: Crear el usuario y GUARDARLO en la variable
usuarios_registrados = crear_usuarios(1)

# Paso 2: Registro y Login (con 3 intentos)
login_valido = iniciar_sesion(usuarios_registrados)
# si es true
if login_valido:
    print("\n1. Gestionar jugadores de tenis")
    print("2. Salir")
    
    opcion = input("\nSelecciona una opción: ")

# Paso 3: Lista y crear jugadores de tennis (10 jugadores)
    if opcion == "1":
        mis_tenistas = crear_jugadores_tenis(2)
# Paso 4: lista de registrar los partidos aleatorios
        registrar_partidos(mis_tenistas)
        # Verificamos los resultados
        for t in mis_tenistas:
            print(f"Jugador: {t['nombre']} | Historial: {t['partidos_ganados']}")
# Paso 5: Ordenar y mostrar resultados
        ordenar_jugadores(mis_tenistas)
else:
    # Si login_valido es False, saltará directamente aquí
    print("Cerrando programa...")
    





