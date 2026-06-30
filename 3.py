def validar_nota():
    while True:
        try:
            nota = float(input("Nota (1.0 a 7.0): "))
            if 1.0 <= nota <= 7.0:
                return nota
            print(" Nota fuera de rango.")
        except ValueError:
            print(" Ingrese un número.")
def calcular_promedio(lista):
    return sum(lista) / len(lista)
def mostrar_estado(alumno, promedio):
    print(f"\nAlumno: {alumno}")
    print(f"Promedio: {promedio:.1f}")
    if promedio >= 4.0:
        print("Estado: APROBADO ")
    else:
        print("Estado: REPROBADO ")
alumno = ""
notas = []
while True:
    print("\n1. Registrar Alumno\n2. Registrar Notas\n3. Ver Reporte\n4. Salir")
    opcion = input("Opción: ")
    
    if opcion == "1":
        alumno = input("Nombre alumno: ")
    elif opcion == "2":
        if alumno == "":
            print("Primero registre un alumno.")
        else:
            notas = [validar_nota(), validar_nota(), validar_nota()]
    elif opcion == "3":
        if alumno == "" or len(notas) == 0:
            print("Faltan datos.")
        else:
            p = calcular_promedio(notas)
            mostrar_estado(alumno, p)
    elif opcion == "4":
        break