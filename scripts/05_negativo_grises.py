"""
Ejercicio 3 - Conversion a negativo y a escala de grises
------------------------------------------------------------
Se parte de la imagen de canales combinados del paso anterior.
"""
import cv2

img = cv2.imread("../outputs/03_canales_combinados.jpg")

# --- Negativo ---
# El negativo se obtiene invirtiendo cada pixel: nuevo = 255 - original
negativo = 255 - img
cv2.imwrite("../outputs/04_negativo.png", negativo)
print("Negativo guardado -> outputs/04_negativo.png")

# --- Escala de grises ---
# cv2.cvtColor con COLOR_BGR2GRAY pondera los canales (R,G,B) segun la
# percepcion humana de luminosidad: 0.299R + 0.587G + 0.114B
grises = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("../outputs/05_escala_grises.png", grises)
print("Escala de grises guardada -> outputs/05_escala_grises.png")
print("Forma imagen en grises (sin canal de color):", grises.shape)
