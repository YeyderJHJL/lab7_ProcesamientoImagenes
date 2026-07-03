"""
Ejercicio 2 - Crear nueva imagen con canales de color combinados
--------------------------------------------------------------------
Se toma el canal ROJO de la imagen 1, el canal VERDE de la imagen 2
y el canal AZUL de la imagen 3 (ya redimensionadas al mismo tamano)
y se combinan en una sola imagen nueva.

Nota: OpenCV usa el orden BGR, por lo tanto:
  canal azul  = indice 0
  canal verde = indice 1
  canal rojo  = indice 2
"""
import cv2
import numpy as np

img1 = cv2.imread("../outputs/02_messi5_resized.jpg")     # de aqui se toma el canal ROJO
img2 = cv2.imread("../outputs/02_baboon_resized.jpg")     # de aqui se toma el canal VERDE
img3 = cv2.imread("../outputs/02_butterfly_resized.jpg")  # de aqui se toma el canal AZUL

# cv2.split separa la imagen en sus 3 canales (B, G, R)
_, _, r1 = cv2.split(img1)   # canal rojo de la imagen 1
_, g2, _ = cv2.split(img2)   # canal verde de la imagen 2
b3, _, _ = cv2.split(img3)   # canal azul de la imagen 3

# cv2.merge junta los 3 canales en el orden B, G, R que espera OpenCV
imagen_combinada = cv2.merge([b3, g2, r1])

cv2.imwrite("../outputs/03_canales_combinados.jpg", imagen_combinada)
print("Imagen combinada guardada -> outputs/03_canales_combinados.jpg")
print("Forma final:", imagen_combinada.shape)
