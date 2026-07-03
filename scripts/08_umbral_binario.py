"""
Ejercicio 6 - Aplicacion de umbral binario (binary threshold)
-------------------------------------------------------------
El umbral binario convierte una imagen en escala de grises a una
imagen puramente blanco/negro: todo pixel con intensidad mayor al
umbral se vuelve blanco (255) y el resto se vuelve negro (0).
"""
import cv2

img = cv2.imread("../images/butterfly.jpg")
grises = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# cv2.threshold(imagen, umbral, valor_max, tipo) -> (umbral_usado, imagen_resultado)
umbral = 120
_, binaria = cv2.threshold(grises, umbral, 255, cv2.THRESH_BINARY)

cv2.imwrite("../outputs/08_grises_previo.png", grises)
cv2.imwrite("../outputs/08_umbral_binario.png", binaria)
print(f"Umbral aplicado: {umbral}")
print("Imagen binaria guardada -> outputs/08_umbral_binario.png")

# Variante con Otsu: calcula el umbral optimo automaticamente
umbral_otsu, binaria_otsu = cv2.threshold(grises, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
cv2.imwrite("../outputs/08_umbral_otsu.png", binaria_otsu)
print(f"Umbral optimo calculado por Otsu: {umbral_otsu}")
