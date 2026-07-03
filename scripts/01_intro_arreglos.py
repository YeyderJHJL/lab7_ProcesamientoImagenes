"""
Paso 0 - Introduccion: listas, arreglos y su relacion con las imagenes
-----------------------------------------------------------------------
Antes de trabajar con imagenes reales, se repasan los conceptos base:
una imagen digital en OpenCV/NumPy no es mas que un arreglo (array)
multidimensional de numeros enteros (0-255) que representan intensidad
de color en cada canal.
"""
import numpy as np

# 1) Crear una lista de Python
lista = [10, 20, 30, 40, 50]
print("Lista original:", lista)

# 2) Convertir la lista en un arreglo de NumPy
arreglo = np.array(lista)
print("Arreglo (numpy):", arreglo, "- tipo:", type(arreglo))

# 3) Crear diferentes tipos de arreglos
ceros = np.zeros((3, 3), dtype=np.uint8)        # arreglo de ceros (imagen negra)
unos = np.ones((3, 3), dtype=np.uint8) * 255    # arreglo de "unos" escalado (imagen blanca)
arreglo_2d = np.array([[1, 2, 3], [4, 5, 6]])   # arreglo bidimensional
print("\nArreglo de ceros (3x3):\n", ceros)
print("\nArreglo de 255 (3x3):\n", unos)
print("\nArreglo 2D manual:\n", arreglo_2d)

# 4) Crear arreglo de numeros aleatorios (simula una imagen con ruido de 5x5 px, 3 canales BGR)
np.random.seed(7)
imagen_aleatoria = np.random.randint(0, 256, (5, 5, 3), dtype=np.uint8)
print("\nArreglo aleatorio tipo imagen (5x5x3):\n", imagen_aleatoria)

# 5) Funciones en arreglos: shape, dtype, min, max, mean
print("\nShape:", imagen_aleatoria.shape)          # (alto, ancho, canales)
print("Dtype:", imagen_aleatoria.dtype)
print("Valor minimo:", imagen_aleatoria.min())
print("Valor maximo:", imagen_aleatoria.max())
print("Promedio:", imagen_aleatoria.mean())
