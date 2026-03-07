def iniciar_sesion(usuarios_registrados):
    intentos = 3
    while intentos > 0:
        print(f"\n--- Inicio de Sesión  ---")
        correo_ingresado = input("Correo: ")
        password_ingresada = input("Contraseña: ")
        
        login_exitoso = False
        
        for usuario in usuarios_registrados:
            if usuario["correo"] == correo_ingresado and usuario["password"] == password_ingresada:
                login_exitoso = True
                break
        
        if login_exitoso:
            print("\n✅ Login exitoso. ¡Bienvenido!")
            return True 
        else:
            intentos -= 1
            if intentos > 0:
                print(f"❌ Credenciales incorrectas. Intentos restantes: {intentos}")
            else:
                print("\n🚫 Cuenta bloqueada temporalmente.")
                return False  
          
    
