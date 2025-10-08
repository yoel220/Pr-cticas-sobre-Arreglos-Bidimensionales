# Matriz de calificaciones
calificaciones = [
    [8, 7, 9],
    [6, 5, 7],
    [9, 8, 10],
    [7, 6, 8]
]

# Promedio por estudiante
for i, estudiante in enumerate(calificaciones):
    promedio = sum(estudiante) / len(estudiante)
    print(f"Promedio del estudiante {i+1}: {promedio:.2f}")

# Promedio por asignatura
num_estudiantes = len(calificaciones)
num_asignaturas = len(calificaciones[0])

for j in range(num_asignaturas):
    suma = sum(calificaciones[i][j] for i in range(num_estudiantes))
    promedio_asignatura = suma / num_estudiantes
    print(f"Promedio de la asignatura {j+1}: {promedio_asignatura:.2f}")
