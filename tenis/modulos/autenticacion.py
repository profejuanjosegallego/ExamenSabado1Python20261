#Aqui se hace el registro y el inicio de sesion 
from modulos.datos import usuariosRegistrados


def registrarUsuario():
    print("\n REGISTRO DE USUARIO")
    correo   = input("Ingresa tu correo: ").strip()
    password = input("Ingresa tu contraseña: ").strip()

    for usuario in usuariosRegistrados:
        if usuario["correo"] == correo:
            print("Este correo ya está registrado.")
            return

    nuevoUsuario = {"correo": correo, "password": password}
    usuariosRegistrados.append(nuevoUsuario)
    print("Usuario registrado exitosamente.")


def iniciarSesion():
    print("\n INICIO DE SESIÓN")
    maxIntentos       = 3
    intentosRestantes = maxIntentos

    while intentosRestantes > 0:
        correo   = input("Correo: ").strip()
        password = input("Contraseña: ").strip()

        for usuario in usuariosRegistrados:
            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso")
                return True

        intentosRestantes -= 1

        if intentosRestantes > 0:
            print(f"Credenciales incorrectas. Intentos restantes: {intentosRestantes}")
        else:
            print("Cuenta bloqueada temporalmente.")
            return False

    return False
