from funcionRegistro import registrar_usuario
from funcionLogin import iniciar_sesion
from obtenerjugadores import obtener_jugadores
from mostrarMenu import mostrar_menu

print("--- SISTEMA DE REGISTRO ---")
usuarios_registrados = registrar_usuario(1)

print("\n--- INICIO DE SESIÓN ---")
# 1. Se ejecuta el login y guardamos si fue True o False
login_exitoso = iniciar_sesion(usuarios_registrados)


if login_exitoso:
    print("\n¡Cargando sistema...")
    lista_jugadores = obtener_jugadores()
    mostrar_menu(lista_jugadores)