def iniciar_sesion(usuarios_registrados):
    intentos = 0
    ingresaste = False
    
    while intentos < 3:
        user_input = input("Ingrese su correo: ")
        password_input = input("Ingrese su contraseña: ")
        
        # 
        for usuario in usuarios_registrados:
            if usuario["correo"] == user_input and usuario["password"] == password_input:
                ingresaste = True
                break 
        
        # 2. Revisamos si tuvimos éxito después de buscar
        if ingresaste:
            print("Login exitoso") 
            return True 
        else:
            intentos += 1
            if intentos < 3:
                numero_intentos = 3 - intentos
                print(f"Credenciales incorrectas. Intentos restantes: {numero_intentos}")
            else:
                print("Cuenta bloqueada temporalmente")
                return False