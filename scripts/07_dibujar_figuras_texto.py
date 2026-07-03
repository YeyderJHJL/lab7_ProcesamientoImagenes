"""
Ejercicio 5 - Dibujo de figuras y texto en imagenes
-------------------------------------------------------
Se dibuja un circulo sobre la cara de la figura (persona) y se anade
un texto que la describe, luego se guarda el resultado.
"""
import cv2

img = cv2.imread("../images/messi5.jpg")

# Coordenadas aproximadas del rostro dentro de la imagen (x, y), radio en pixeles
centro_cara = (245, 75)
radio = 30

# Dibujar circulo (color BGR, grosor de linea 3)
cv2.circle(img, centro_cara, radio, (0, 255, 255), 3)

# Anadir texto descriptivo
cv2.putText(
    img,
    "Persona",
    (centro_cara[0] - radio - 20, centro_cara[1] - radio - 15),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 255, 255),
    2,
    cv2.LINE_AA,
)

cv2.imwrite("../outputs/07_figura_con_texto.jpg", img)
print("Imagen con circulo y texto guardada -> outputs/07_figura_con_texto.jpg")

# --- Segundo ejemplo con un animal ---
img2 = cv2.imread("../images/baboon.jpg")
centro_cara2 = (256, 220)
radio2 = 150
cv2.circle(img2, centro_cara2, radio2, (0, 0, 255), 4)
cv2.putText(
    img2,
    "Animal (mandril)",
    (40, 40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1.0,
    (0, 0, 255),
    2,
    cv2.LINE_AA,
)
cv2.imwrite("../outputs/07b_animal_con_texto.jpg", img2)
print("Segundo ejemplo guardado -> outputs/07b_animal_con_texto.jpg")
