"""
Ejercicio 2: Sistema de Reservas de Biblioteca
Asignatura: Fundamentos de Programación FPY1101

Funcionalidades:
- registrar_usuario(): solicita nombre y carrera del usuario.
- registrar_libro(): solicita el libro y los días de préstamo, advirtiendo si supera 14 días.
- generar_resumen(): muestra el reporte final de la reserva.
"""
def registrar_usuario():
    nombre = input("Nombre del estudiante: ")
    carrera = input("Carrera: ")
    return nombre, carrera

def registrar_libro():
    libro = input("Título del libro a solicitar: ")
    while True:
        try:
            dias = int(input("Cantidad de días de préstamo: "))
            if dias > 0:
                return libro, dias
            print("Los días deben ser mayores a 0.")
        except ValueError:
            print("Error: Ingrese un número entero.")

def generar_resumen(nombre, carrera, libro, dias):
    print("\n=============================")
    print("     RESUMEN DE RESERVA      ")
    print("=============================")
    print(f"Estudiante: {nombre}")
    print(f"Carrera: {carrera}")
    print(f"Libro: {libro}")
    print(f"Días de préstamo: {dias}")
    
    if dias > 14:
        print("\nADVERTENCIA: El préstamo supera los 14 días permitidos.")
        print("Sujeto a multas o retención de biblioteca.")
    else:
        print("\n✅ Préstamo dentro del plazo reglamentario.")

print("--- Sistema de Biblioteca ---")
nom, carr = registrar_usuario()
lib, d = registrar_libro()
generar_resumen(nom, carr, lib, d)