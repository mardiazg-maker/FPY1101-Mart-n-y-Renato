def validar_temperatura(valor):
    try:
        return float(valor)
    except ValueError:
        print(" Debe ser un número.")
        return None
def calcular_promedio(lista):
    return sum(lista) / len(lista)
def obtener_alerta(promedio):
    if promedio > 30:
        return "Alerta: Calor "
    elif promedio < 10:
        return "Alerta: Frío "
    return "Normal "
temperaturas = []
while len(temperaturas) < 5:
    entrada = input("Ingrese temperatura: ")
    temp = validar_temperatura(entrada)
    if temp is not None:
        temperaturas.append(temp)
prom = calcular_promedio(temperaturas)
print("\n--- REPORTE ---")
print("Temperaturas:", temperaturas)
print("Promedio:", prom)
print("Estado:", obtener_alerta(prom))


#Probando el github
