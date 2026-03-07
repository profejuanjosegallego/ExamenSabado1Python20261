def iniciar_sesion(usuarios):
    intentos = 3
    
    while intentos > 0:
        correo = input("Ingrese su correo: ")
        contrasena = input("Ingrese su contraseña: ")
        
        for usuario in usuarios:
            if usuario["correo"] == correo and usuario["contrasena"] == contrasena:
                print("Login exitoso")
                return True
        
        intentos -= 1
        print(f"Credenciales incorrectas.. Intentos restantes: {intentos}")
        
    print("Cuenta bloqueada temporalmente. ❌")
    return None  # ← bloqueo explícito