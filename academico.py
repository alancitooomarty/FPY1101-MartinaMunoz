"""
Ejercicio 3: Mini ERP Académico
Asignatura: Fundamentos de Programación FPY1101

Funcionalidades:
- Menú principal controlado con while.
- Registrar alumno y notas.
- Calcular promedio.
- Mostrar estado académico (Aprobado / Reprobado).
- Validar que las notas estén entre 1.0 y 7.0.
- Uso de funciones con retorno y sin retorno.
"""

alumno = ""
notas = []

def registrar_alumno():
    global alumno
    alumno = input("Ingrese el nombre del alumno: ")
    print(f"✅ Alumno {alumno} registrado con éxito.")

def ingresar_notas():
    global notas
    if not alumno:
        print("Primero debes registrar un alumno (Opción 1).")
        return
    
    notas = []
    for i in range(3):
        while True:
            try:
                nota = float(input(f"Ingrese nota {i+1} (1.0 al 7.0): "))
                if 1.0 <= nota <= 7.0:
                    notas.append(nota)
                    break
                print("La nota debe estar entre 1.0 y 7.0.")
            except ValueError:
                print("Ingrese un número decimal válido.")

def calcular_promedio():
    if not notas:
        return 0.0
    return sum(notas) / len(notas)

def mostrar_estado_academico():
    if not alumno or not notas:
        print("Faltan datos del alumno o notas.")
        return
    
    promedio = calcular_promedio()
    print("\n=============================")
    print(f" ESTADO ACADÉMICO: {alumno.upper()} ")
    print("=============================")
    print(f"Notas: {notas}")
    print(f"Promedio Final: {promedio:.1f}")
    
    if promedio >= 4.0:
        print("Estado: APROBADO")
    else:
        print("Estado: REPROBADO")

while True:
    print("\n--- MINI ERP ACADÉMICO ---")
    print("1. Registrar Alumno")
    print("2. Ingresar Notas")
    print("3. Mostrar Estado Académico")
    print("4. Salir")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        registrar_alumno()
    elif opcion == "2":
        ingresar_notas()
    elif opcion == "3":
        mostrar_estado_academico()
    elif opcion == "4":
        print("Saliendo del sistema ERP. ¡Hasta pronto!")
        break
    else:
        print("Opción inválida, intente nuevamente.")