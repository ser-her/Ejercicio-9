import numpy as np

# 1. Array de 10 números enteros aleatorios entre 0 y 100
array_enteros = np.random.randint(0, 101, 10)
print("Array enteros:", array_enteros)

# 2. Array de 5 números decimales entre 0 y 1
array_decimales = np.random.rand(5)
print("Array decimales:", array_decimales)

# 3. Dos arrays de longitud 5 y concatenarlos
array1 = np.random.randint(0, 100, 5)
array2 = np.random.randint(0, 100, 5)
concatenado = np.concatenate((array1, array2))
print("Concatenado:", concatenado)

# 4. Array de 10 elementos separado en dos de 5
array_total = np.random.randint(0, 100, 10)
parte1, parte2 = np.split(array_total, 2)
print("Parte 1:", parte1)
print("Parte 2:", parte2)

# 5. Matriz 3x3 de números decimales
matriz = np.random.rand(3, 3)
print("Matriz 3x3:\n", matriz)

# 6. Seleccionar 3 elementos al azar de un array
array_seleccion = np.random.randint(0, 100, 10)
seleccionados = np.random.choice(array_seleccion, 3, replace=False)
print("Seleccionados:", seleccionados)

# 7. Calcular la media de un array
array_media = np.random.randint(0, 101, 10)
media = np.mean(array_media)
print("Array:", array_media)
print("Media:", media)
