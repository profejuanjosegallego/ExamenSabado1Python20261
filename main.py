from auth import registrar_usuario, login_usuario
from players import inicializar_jugadores, mostrar_jugadores, ordenar_jugadores_por_ganados

# Variable global que simula la BD
usuarios_registrados = []

def menu_gestion_jugadores(jugadores_tenis):
    """Submenú para gestionar los jugadores."""
    while True:
        print("\n--- GESTIÓN DE JUGADORES ---")
        print("1. Mostrar todos los jugadores")
        print("2. Ordenar por partidos ganados (Menor a Mayor)")
        print("3. Volver al menú inicial")
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            mostrar_jugadores(jugadores_tenis)
        elif opcion == "2":
            ordenar_jugadores_por_ganados(jugadores_tenis)
        elif opcion == "3":
            break
        else:
            print("Opción inválida.")

def main():
    """Orquestador principal del programa."""
    jugadores_tenis = inicializar_jugadores()
    
    while True:
        print("\n=== BIENVENIDO A LA ACADEMIA DE TENIS ===")
        print("1. Registrarse")
        print("2. Iniciar Sesión")
        print("3. Salir")
        
        opcion_inicial = input("Seleccione una opción: ").strip()
        
        if opcion_inicial == "1":
            registrar_usuario(usuarios_registrados)
        elif opcion_inicial == "2":
            if not usuarios_registrados:
                print("No hay usuarios registrados. Regístrese primero.")
            else:
                if login_usuario(usuarios_registrados):
                    # Menú principal tras login exitoso
                    while True:
                        print("\n--- MENÚ PRINCIPAL ---")
                        print("1. Gestionar jugadores de tenis")
                        print("2. Salir")
                        
                        opcion_menu = input("Seleccione una opción: ").strip()
                        
                        if opcion_menu == "1":
                            menu_gestion_jugadores(jugadores_tenis)
                        elif opcion_menu == "2":
                            print("Cerrando sesión...")
                            break
                        else:
                            print("Opción inválida.")
                else:
                    # El bloqueo ocurre dentro de login_usuario
                    print("Saliendo del programa por bloqueo de cuenta...")
                    break
        elif opcion_inicial == "3":
            print("¡Gracias por usar nuestro sistema!")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
