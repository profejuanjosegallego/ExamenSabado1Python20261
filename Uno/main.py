from registro import registrar_usuarios
from acceso import iniciar_sesion
from diccionarios import (crear_lista_jugadores, mostrar_jugadores,
                          agregar_jugador, insertar_jugador,
                          eliminar_por_nombre, eliminar_ultimo,
                          ordenar_jugadores)

if __name__ == "__main__":
    usuarios = registrar_usuarios(3)
    usuario_activo = iniciar_sesion(usuarios)

    if usuario_activo:
        jugadores = crear_lista_jugadores()

        while True:
            print("\n===== MENÚ PRINCIPAL =====")
            print("1. Mostrar todos los jugadores")
            print("2. Agregar jugador al final (append)")
            print("3. Insertar jugador en posición (insert)")
            print("4. Eliminar jugador por nombre (remove)")
            print("5. Eliminar último jugador (pop)")
            print("6. Ordenar por partidos ganados (sort)")
            print("7. Salir")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                mostrar_jugadores(jugadores)
            elif opcion == "2":
                agregar_jugador(jugadores)
            elif opcion == "3":
                insertar_jugador(jugadores)
            elif opcion == "4":
                eliminar_por_nombre(jugadores)
            elif opcion == "5":
                eliminar_ultimo(jugadores)
            elif opcion == "6":
                ordenar_jugadores(jugadores)
            elif opcion == "7":
                print("¡Hasta luego! 👋")
                break
            else:
                print("Opción inválida. ❌")