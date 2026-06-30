def registrar_usuario():
    nom = input("Nombre: ")
    car = input("Carrera: ")
    return nom, car
def registrar_libro():
    lib = input("Libro: ")
    dias = int(input("Días de préstamo: "))
    return lib, dias
def generar_resumen(usuario, carrera, libro, dias):
    print("\n--- RESUMEN ---")
    print(f"Usuario: {usuario} | Carrera: {carrera}")
    print(f"Libro: {libro} | Días: {dias}")
    if dias > 14:
        print(" ¡Alerta! Supera los 14 días permitidos.")
u, c = registrar_usuario()
l, d = registrar_libro()
generar_resumen(u, c, l, d)