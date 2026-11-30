# SPDX-License-Identifier: GPL-3.0-or-later
"""Escalado de la ventana: el juego dibuja en una superficie lógica de tamaño
fijo (WINDOW_W x WINDOW_H) que se escala a la ventana real manteniendo la
proporción, con barras negras (letterbox) si sobra espacio."""
from .constants import WINDOW_H, WINDOW_W

MIN_W, MIN_H = 770, 546          # ~70% del tamaño lógico


SCALE_MODES = ("suave", "nitido")
DEFAULT_SCALE_MODE = "suave"
# Con la ventana apenas más grande que el tamaño lógico (hasta +6%) se dibuja
# 1:1 con un borde fino en vez de reescalar: queda nítido y casi no se nota.
SNAP_TOLERANCE = 0.06


def compute_viewport(win_w, win_h, logical_w=WINDOW_W, logical_h=WINDOW_H,
                     mode=DEFAULT_SCALE_MODE):
    """Devuelve (scale, x, y, w, h): dónde y a qué tamaño va la superficie
    lógica dentro de una ventana de win_w x win_h.

    - "suave": la mayor escala que entra (escalado suave), salvo que quede muy
      cerca de 1:1, en cuyo caso se dibuja 1:1 (píxeles exactos).
    - "nitido": si la ventana es más grande que el juego, escala entera (1x,
      2x, 3x...) para que cada píxel lógico ocupe un bloque exacto de píxeles
      reales (ideal en pantallas HiDPI/4K); si es más chica, como "suave"."""
    win_w, win_h = max(1, win_w), max(1, win_h)
    scale = min(win_w / logical_w, win_h / logical_h)
    if mode == "nitido" and scale >= 1:
        scale = float(int(scale))
    elif 1 <= scale < 1 + SNAP_TOLERANCE:
        scale = 1.0
    w = max(1, round(logical_w * scale))
    h = max(1, round(logical_h * scale))
    return scale, (win_w - w) // 2, (win_h - h) // 2, w, h


def is_integer_scale(scale):
    return scale >= 1 and float(scale).is_integer()


def scale_frame(surface, size, scale):
    """Escala el cuadro lógico al tamaño de destino: copia directa a 1:1,
    vecino más cercano en escalas enteras (bordes nítidos) y smoothscale
    (suavizado) en el resto."""
    import pygame
    if surface.get_size() == tuple(size):
        return surface
    if is_integer_scale(scale):
        return pygame.transform.scale(surface, size)
    return pygame.transform.smoothscale(surface, size)


def window_to_logical(pos, viewport, logical_w=WINDOW_W, logical_h=WINDOW_H):
    """Convierte una posición del mouse en la ventana a coordenadas lógicas.
    Fuera del área del juego (en las barras negras) devuelve (-1, -1), que
    no coincide con ningún botón ni casilla."""
    scale, x0, y0, w, h = viewport
    x, y = pos
    if not (x0 <= x < x0 + w and y0 <= y < y0 + h):
        return (-1, -1)
    lx = min(logical_w - 1, int((x - x0) / scale))
    ly = min(logical_h - 1, int((y - y0) / scale))
    return (lx, ly)


def clamp_window_size(w, h):
    """Respeta el tamaño mínimo de la ventana."""
    return max(MIN_W, w), max(MIN_H, h)


def parse_window_size(value):
    """Valida el "window_size" de settings.json: [ancho, alto] enteros
    positivos. Devuelve una tupla o None si no sirve."""
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        return None
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in value):
        return None
    w, h = int(value[0]), int(value[1])
    if w <= 0 or h <= 0 or w > 20000 or h > 20000:
        return None
    return w, h


def restore_window_size(saved, desktop_size):
    """Tamaño con el que arrancar: el guardado (si es válido) acotado al
    escritorio y al mínimo; si no hay, el inicial según el escritorio."""
    size = parse_window_size(saved)
    if size is None:
        return initial_window_size(desktop_size)
    dw, dh = desktop_size
    w, h = size
    if dw > 0 and dh > 0:
        w, h = min(w, dw), min(h, dh)
    return clamp_window_size(w, h)


def enable_windows_dpi_awareness():
    """En Windows con escalado (125%/150%...), sin esto el sistema estira la
    ventana como un bitmap (se ve borrosa) y SDL recibe tamaños "virtuales".
    Hay que llamarlo antes de crear la ventana. En otros sistemas no hace nada.
    Devuelve True si se pudo activar."""
    import sys
    if sys.platform != "win32":
        return False
    import ctypes
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)   # per-monitor
        return True
    except (AttributeError, OSError):
        pass
    try:
        return bool(ctypes.windll.user32.SetProcessDPIAware())   # Vista/7
    except (AttributeError, OSError):
        return False


def initial_window_size(desktop_size, fraction=0.85):
    """Tamaño inicial: la mayor ventana con la proporción del juego que entre
    en `fraction` del escritorio (nunca menos que el mínimo)."""
    dw, dh = desktop_size
    scale = min(dw * fraction / WINDOW_W, dh * fraction / WINDOW_H)
    return clamp_window_size(round(WINDOW_W * scale), round(WINDOW_H * scale))
