# Funcion que registra un usuario
def registrar_usuario():
    usuario = {}
    usuario["correo"] = input("Ingrese su correo: ")
    usuario["password"] = input("Ingrese su contraseña: ")
    return usuario
