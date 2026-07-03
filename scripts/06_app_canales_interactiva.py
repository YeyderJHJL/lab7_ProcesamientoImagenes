"""
Ejercicio 4 - Aplicacion interactiva de visualizacion de canales de color
------------------------------------------------------------------------
Muestra una imagen en una ventana. El usuario presiona:
  'r' -> activa/desactiva el canal ROJO
  'g' -> activa/desactiva el canal VERDE
  'b' -> activa/desactiva el canal AZUL
  'q' -> cierra la aplicacion

IMPORTANTE: este programa requiere una ventana grafica (GUI) real, por lo
que debe ejecutarse en tu computador local (no en un servidor sin
pantalla). Se ejecuta con: python 06_app_canales_interactiva.py
"""
import cv2
import numpy as np

img = cv2.imread("../images/baboon.jpg")

# Estado de cada canal: True = visible, False = oculto
canales_visibles = {"b": True, "g": True, "r": True}

def aplicar_canales(imagen, estado):
    b, g, r = cv2.split(imagen)
    if not estado["b"]:
        b = np.zeros_like(b)
    if not estado["g"]:
        g = np.zeros_like(g)
    if not estado["r"]:
        r = np.zeros_like(r)
    return cv2.merge([b, g, r])

def main():
    cv2.namedWindow("Canales de color - r/g/b para alternar, q para salir")
    while True:
        salida = aplicar_canales(img, canales_visibles)
        cv2.imshow("Canales de color - r/g/b para alternar, q para salir", salida)
        tecla = cv2.waitKey(1) & 0xFF

        if tecla == ord('r'):
            canales_visibles["r"] = not canales_visibles["r"]
            print("Canal ROJO:", "visible" if canales_visibles["r"] else "oculto")
        elif tecla == ord('g'):
            canales_visibles["g"] = not canales_visibles["g"]
            print("Canal VERDE:", "visible" if canales_visibles["g"] else "oculto")
        elif tecla == ord('b'):
            canales_visibles["b"] = not canales_visibles["b"]
            print("Canal AZUL:", "visible" if canales_visibles["b"] else "oculto")
        elif tecla == ord('q'):
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
