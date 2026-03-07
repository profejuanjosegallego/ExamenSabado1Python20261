def crear_jugadores_tenis(cantidad):
    jugadores_tenis = []
    
    for i in range(cantidad):
        print(f"\n--- Registro Tenista {i + 1} ---")
        tenista = {
            "id": int(input("ID (cedula): ")),
            "nombre": input("Nombre: "),
            "pais": input("País: "),
            "edad": int(input("Edad: ")),
            "estado": input("Estado (ACTIVO/LESIONADO): ").upper(),
            "partidos_ganados": []  
        }
        jugadores_tenis.append(tenista)
        
    return jugadores_tenis