# Gestión de calificaciones proyecto Cuatro


class Alumno:
    def __init__(self, nombre, matricula, calificaciones):
        self.nombre = nombre
        self.matricula = matricula
        self.calificaciones = calificaciones   # lista de enteros

    def promedio(self):
        return sum(self.calificaciones) / len(self.calificaciones)


alumnos = []   # lista de alumnos
matriz = []    # una fila de calificaciones por alumno

total = int(input("¿Cuántos alumnos son?: "))

for i in range(total):
    print(f"\nAlumno {i + 1}")
    nombre = input("Nombre: ")
    matricula = input("Matrícula: ")

    notas = []
    for j in range(3):
        nota = int(input(f"Calificación {j + 1}: "))
        notas.append(nota)

    alumnos.append(Alumno(nombre, matricula, notas))
    matriz.append(notas)

print("\n--- Matriz de calificaciones ---")
for fila in matriz:
    print(fila)

print("\n--- Promedios ---")
promedios = []
for alumno in alumnos:
    promedios.append(alumno.promedio())
    print(f"{alumno.nombre} ({alumno.matricula}): {alumno.promedio():.2f}")

print("\n--- Estadísticas del grupo ---")
print(f"Promedio mayor: {max(promedios):.2f}")
print(f"Promedio menor: {min(promedios):.2f}")
print(f"Promedio general: {sum(promedios) / len(promedios):.2f}")