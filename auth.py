
def registrar_usuario(usuarios_registrados):
    """Permite crear un usuario con correo y contraseña."""
    print("\n--- REGISTRO DE USUARIO ---")
    correo = input("Ingrese su correo: ").strip()
    password = input("Ingrese su password: ").strip()
    
    # Guardar en la estructura
    usuarios_registrados.append({"correo": correo, "password": password})
    print(f"¡Usuario {correo} registrado exitosamente!")

def login_usuario(usuarios_registrados):
    """Pide correo y contraseña con un máximo de 3 intentos."""
    print("\n--- LOGIN ---")
    intentos = 3
    
    while intentos > 0:
        correo_login = input("Correo: ").strip()
        pass_login = input("Password: ").strip()
        
        # Verificar si existe el usuario
        login_exitoso = False
        for user in usuarios_registrados:
            if user["correo"] == correo_login and user["password"] == pass_login:
                login_exitoso = True
                break
        
        if login_exitoso:
            print("\n>>> Login exitoso")
            return True
        else:
            intentos -= 1
            if intentos > 0:
                print(f"Credenciales incorrectas. Intentos restantes: {intentos}")
            else:
                print("Cuenta bloqueada temporalmente")
                return False
    return False
