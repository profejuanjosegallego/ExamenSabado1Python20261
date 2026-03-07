from modulos.autenticacion import registrarUsuario, iniciarSesion
from modulos.menus import menuPrincipal


def main():
    """Función principal que inicia el sistema de la academia."""
    print("   🎾  SISTEMA DE GESTIÓN - ACADEMIA DE TENIS")
    print("=" * 50)

    while True:
        print("\n  1. Registrarse")
        print("  2. Iniciar sesión")
        print("  3. Salir")

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":
            registrarUsuario()
        elif opcion == "2":
            if iniciarSesion():
                menuPrincipal()
        elif opcion == "3":
            print("\n ¡Hasta luego!")
            break
        else:
            print(" Opción no válida.")


main()
