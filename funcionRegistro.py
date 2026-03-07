
def registrar_usuario(numero_usuarios):
    lista_usuarios = []
    
    for _ in range(numero_usuarios):
        usuario = {
            "correo": input("Ingrese su correo a registrar: "), 
            "password": input("Ingrese su contraseña a registrar: ")      
        }
        
        lista_usuarios.append(usuario) 
        
    return lista_usuarios








    
        