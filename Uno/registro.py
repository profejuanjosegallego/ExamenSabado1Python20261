def registrar_usuarios(numeroUsuarios):
    usuarios = []
    for _ in range(numeroUsuarios):
        usuario = {}
        usuario["correo"]= input(f"Ingrese el correo : ")
        usuario["contrasena"] = input(f"Ingrese la contraseña : ")
        usuarios.append(usuario)
    return usuarios


