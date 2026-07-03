"""
Ejercicio 7 - Programa de dibujo interactivo con eventos de mouse y teclado
-----------------------------------------------------------------------------
Controles:
  Click izquierdo + arrastrar  -> dibuja un CIRCULO (desde el punto inicial
                                   hasta donde se suelta el mouse)
  Click derecho + arrastrar    -> dibuja un RECTANGULO
  Tecla 'c'                    -> cambia el color activo (ciclo BGR)
  Tecla 'u'                    -> deshacer (undo) la ultima figura dibujada
  Tecla 's'                    -> guardar el dibujo final como imagen
  Tecla 'q'                    -> salir del programa

IMPORTANTE: requiere ventana grafica (GUI); ejecutar en tu computador
local con: python 09_dibujo_interactivo.py
"""
import cv2
import numpy as np

ANCHO, ALTO = 700, 500
lienzo_base = np.ones((ALTO, ANCHO, 3), dtype=np.uint8) * 255  # lienzo blanco

# Historial de figuras dibujadas, cada una es un dict con su tipo y datos
historial = []

colores = [(0, 0, 255), (0, 255, 0), (255, 0, 0), (0, 0, 0)]  # rojo, verde, azul, negro
indice_color = 0

dibujando = False
punto_inicial = (0, 0)
figura_actual = None  # "circulo" o "rectangulo"


def redibujar():
    """Reconstruye el lienzo a partir del historial (para soportar undo)."""
    lienzo = lienzo_base.copy()
    for figura in historial:
        if figura["tipo"] == "circulo":
            cv2.circle(lienzo, figura["centro"], figura["radio"], figura["color"], 2)
        elif figura["tipo"] == "rectangulo":
            cv2.rectangle(lienzo, figura["p1"], figura["p2"], figura["color"], 2)
    return lienzo


def callback_mouse(evento, x, y, flags, param):
    global dibujando, punto_inicial, figura_actual

    if evento == cv2.EVENT_LBUTTONDOWN:
        dibujando = True
        figura_actual = "circulo"
        punto_inicial = (x, y)

    elif evento == cv2.EVENT_RBUTTONDOWN:
        dibujando = True
        figura_actual = "rectangulo"
        punto_inicial = (x, y)

    elif evento == cv2.EVENT_MOUSEMOVE and dibujando:
        pass  # la vista previa se dibuja en el loop principal

    elif evento in (cv2.EVENT_LBUTTONUP, cv2.EVENT_RBUTTONUP) and dibujando:
        dibujando = False
        color = colores[indice_color]
        if figura_actual == "circulo":
            radio = int(np.hypot(x - punto_inicial[0], y - punto_inicial[1]))
            historial.append({"tipo": "circulo", "centro": punto_inicial, "radio": radio, "color": color})
        elif figura_actual == "rectangulo":
            historial.append({"tipo": "rectangulo", "p1": punto_inicial, "p2": (x, y), "color": color})


def main():
    global indice_color

    cv2.namedWindow("Dibujo interactivo")
    cv2.setMouseCallback("Dibujo interactivo", callback_mouse)

    while True:
        lienzo = redibujar()
        cv2.putText(lienzo, f"Color actual: {colores[indice_color]}  (c=cambiar, u=deshacer, s=guardar, q=salir)",
                    (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 100, 100), 1, cv2.LINE_AA)
        cv2.imshow("Dibujo interactivo", lienzo)

        tecla = cv2.waitKey(20) & 0xFF
        if tecla == ord('c'):
            indice_color = (indice_color + 1) % len(colores)
        elif tecla == ord('u'):
            if historial:
                historial.pop()
                print("Ultima figura eliminada (undo)")
        elif tecla == ord('s'):
            cv2.imwrite("../outputs/09_dibujo_final.png", lienzo)
            print("Dibujo guardado -> outputs/09_dibujo_final.png")
        elif tecla == ord('q'):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
