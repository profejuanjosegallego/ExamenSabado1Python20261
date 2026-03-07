def crear_usuarios(numero_usuarios):
    lista_usuarios = [] 
    
    for i in range(numero_usuarios):        
        usuario = {
            "nombre": input("Digita tu nombre: "),
            "correo": input("Digita tu correo: "),
            "password": input("Digita tu contraseña: ")
        }
        lista_usuarios.append(usuario)
    return lista_usuarios