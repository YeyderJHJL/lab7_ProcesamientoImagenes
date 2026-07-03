"""
Ejercicio 1 - Redimensionar imagenes
--------------------------------------
Se abren 3 imagenes a color (con persona/animal) y se redimensionan
todas al tamano de la imagen mas grande de las tres, usando
cv2.resize() con interpolacion cubica (mejor calidad al agrandar).
"""
import cv2

# Abrir las 3 imagenes
img1 = cv2.imread("../images/messi5.jpg")     # persona
img2 = cv2.imread("../images/baboon.jpg")     # animal (mandril)
img3 = cv2.imread("../images/butterfly.jpg")  # animal (mariposa)

imagenes = {"messi5.jpg": img1, "baboon.jpg": img2, "butterfly.jpg": img3}

# Encontrar la imagen con mayor area (alto x ancho)
nombre_mayor = max(imagenes, key=lambda k: imagenes[k].shape[0] * imagenes[k].shape[1])
alto_max, ancho_max = imagenes[nombre_mayor].shape[:2]
print(f"Imagen mas grande: {nombre_mayor} -> {ancho_max}x{alto_max}")

# Redimensionar las 3 imagenes al mismo tamano
img1_r = cv2.resize(img1, (ancho_max, alto_max), interpolation=cv2.INTER_CUBIC)
img2_r = cv2.resize(img2, (ancho_max, alto_max), interpolation=cv2.INTER_CUBIC)
img3_r = cv2.resize(img3, (ancho_max, alto_max), interpolation=cv2.INTER_CUBIC)

for nombre, im in zip(["messi5", "baboon", "butterfly"], [img1_r, img2_r, img3_r]):
    print(f"{nombre} redimensionada -> {im.shape}")
    cv2.imwrite(f"../outputs/02_{nombre}_resized.jpg", im)

print("Las 3 imagenes fueron redimensionadas y guardadas en outputs/")
