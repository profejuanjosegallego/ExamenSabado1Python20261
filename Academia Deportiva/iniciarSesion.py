# Funcion que valida el login con maximo 3 intentos
def iniciar_sesion(usuarios):
    intentos = 0
    while intentos < 3:
        correo = input("Correo: ")
        password = input("Contraseña: ")
        for usuario in usuarios:
            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso")
                return True
        intentos += 1
        print(f"Credenciales incorrectas. Intentos restantes: {3 - intentos}")
    print("Cuenta bloqueada temporalmente")
    return False
