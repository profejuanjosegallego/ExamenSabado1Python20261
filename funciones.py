usuarios = []

def registrar_usuario():
    print("--- REGISTRO DE USUARIO ---")
    correo = input("Ingrese correo: ")
    password = input("Ingrese contraseña: ")

    usuario = {
        "correo": correo,
        "password": password
    }

    usuarios.append(usuario)
    print("Usuario registrado correctamente.\n")


def login():
    print("\n--- LOGIN ---")
    intentos = 3

    while intentos > 0:
        correo = input("Correo: ")
        password = input("Contraseña: ")

        for usuario in usuarios:
            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso\n")
                return True

        intentos -= 1
        print(f"Credenciales incorrectas. Intentos restantes: {intentos}")

    print("Cuenta bloqueada temporalmente")
    return False


jugadores_tenis = []


def registrar_jugador():

    print("\n--- REGISTRAR JUGADOR ---")

    id_jugador = len(jugadores_tenis) + 1
    nombre = input("Nombre del jugador: ")
    pais = input("País: ")
    edad = int(input("Edad: "))

    partidos = []

    for i in range(3):
        ganados = int(input(f"Partidos ganados torneo {i+1}: "))
        partidos.append(ganados)

    estado = input("Estado (ACTIVO / LESIONADO): ")

    jugador = {
        "id": id_jugador,
        "nombre": nombre,
        "pais": pais,
        "edad": edad,
        "partidosGanados": partidos,
        "estado": estado
    }

    jugadores_tenis.append(jugador)

    print("Jugador registrado correctamente.\n")


def mostrar_jugadores():
    print("\n--- LISTA DE JUGADORES ---")

    for jugador in jugadores_tenis:
        total = sum(jugador["partidosGanados"])

        print(f"""
ID: {jugador['id']}
Nombre: {jugador['nombre']}
País: {jugador['pais']}
Edad: {jugador['edad']}
Partidos ganados: {jugador['partidosGanados']}
Total ganados: {total}
Estado: {jugador['estado']}
-------------------------
""")


def ordenar_por_partidos():
    print("\n--- JUGADORES ORDENADOS POR PARTIDOS GANADOS ---")

    jugadores_ordenados = sorted(
        jugadores_tenis,
        key=lambda j: sum(j["partidosGanados"])
    )

    for jugador in jugadores_ordenados:
        total = sum(jugador["partidosGanados"])
        print(f"{jugador['nombre']} - Total partidos ganados: {total}")


def menu_jugadores():

    while True:

        print("""
        --- GESTIÓN DE JUGADORES ---
        1. Registrar jugador
        2. Mostrar jugadores
        3. Ordenar jugadores por partidos ganados
        4. Volver
        """)

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_jugador()

        elif opcion == "2":
            mostrar_jugadores()

        elif opcion == "3":
            ordenar_por_partidos()

        elif opcion == "4":
            break

        else:
            print("Opción inválida")


def menu_principal():

    while True:

        print("""
            --- MENU PRINCIPAL ---
            1. Gestionar jugadores de tenis
            2. Salir
            """)

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menu_jugadores()

        elif opcion == "2":
            print("Programa finalizado")
            break

        else:
            print("Opción inválida")


def main():

    while True:

        print("""
            --- SISTEMA ACADEMIA TENIS ---
            1. Registrar usuario
            2. Login
            3. Salir
            """)

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_usuario()

        elif opcion == "2":
            acceso = login()
            if acceso:
                menu_principal()

        elif opcion == "3":
            print("Hasta luego")
            break

        else:
            print("Opción inválida")


main()