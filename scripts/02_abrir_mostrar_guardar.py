"""
Paso 1 - Abrir imagen, convertirla en arreglo, mostrarla y guardarla
---------------------------------------------------------------------
OpenCV lee las imagenes directamente como arreglos NumPy con formato
BGR (Blue-Green-Red), a diferencia de librerias como PIL/matplotlib
que usan RGB.
"""
import cv2

# Abrir imagen (cv2.imread ya la devuelve como un arreglo numpy)
img = cv2.imread("../images/messi5.jpg")

# Confirmar que es un arreglo y ver sus propiedades
print("Tipo de dato:", type(img))
print("Forma (alto, ancho, canales):", img.shape)
print("Tipo de cada pixel:", img.dtype)

# Mostrar la imagen en una ventana (entorno local con GUI)
# cv2.imshow("Imagen original", img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# Guardar una copia para verificar el proceso de guardado
cv2.imwrite("../outputs/01_copia_guardada.jpg", img)
print("Imagen guardada correctamente en outputs/01_copia_guardada.jpg")
