# Ingreso de dimensiones
filas = int(input("Ingrese el numero de filas: "))
columnas = int(input("Ingrese el numero de columnas: "))

# Crear matriz vacia
matriz = []

# Ingreso de valores
for i in range(filas):
    fila = []
    for j in range(columnas):
        valor = int(input(f"Ingrese el valor para la posicion [{i}][{j}]: "))
        fila.append(valor)
    matriz.append(fila)

# Mostrar matriz
print("\nMatriz completa:")
for fila in matriz:
    print(fila)

# Inicializar maximo y minimo
max_val = matriz[0][0]
min_val = matriz[0][0]
pos_max = (0, 0)
pos_min = (0, 0)

# Recorrer la matriz
for i in range(filas):
    for j in range(columnas):
        if matriz[i][j] > max_val:
            max_val = matriz[i][j]
            pos_max = (i, j)
        if matriz[i][j] < min_val:
            min_val = matriz[i][j]
            pos_min = (i, j)

# Mostrar resultados
print(f"\nValor maximo: {max_val} en la posicion {pos_max}")
print(f"Valor minimo: {min_val} en la posicion {pos_min}")
