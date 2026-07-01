"""
Ejercicio 1: Sistema de Gestión de Temperaturas
Asignatura: Fundamentos de Programación FPY1101

Funcionalidades:
- Registrar 5 temperaturas.
- validar_temperatura(): valida que el dato ingresado sea un número usando try-except.
- calcular_promedio(): calcula el promedio de las temperaturas registradas.
- obtener_alerta(): entrega un mensaje de alerta según el promedio obtenido.
- Reporte final con todos los datos.
"""
def validar_temperatura():
    while True:
        try:
            temp = float(input("Ingrese la temperatura (°C): "))
            return temp
        except ValueError:
            print("Error: Por favor, ingrese un número válido.")

def calcular_promedio(temperaturas):
    if not temperaturas:
        return 0
    return sum(temperaturas) / len(temperaturas)

def obtener_alerta(promedio):
    if promedio < 10:
        return "Alerta: Temperatura promedio baja 🥶"
    elif 10 <= promedio <= 25:
        return "Temperatura promedio normal 🌤️"
    else:
        return "Alerta: Temperatura promedio alta 🔥"

temperaturas = []
print("--- Registro de 5 Temperaturas ---")
for i in range(5):
    print(f"Temperatura {i+1}:")
    temp = validar_temperatura()
    temperaturas.append(temp)

promedio = calcular_promedio(temperaturas)
alerta = obtener_alerta(promedio)

print("\n=============================")
print("       REPORTE FINAL         ")
print("=============================")
print(f"Temperaturas registradas: {temperaturas}")
print(f"Promedio: {promedio:.2f}°C")
print(f"Estado: {alerta}")