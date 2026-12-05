# SPDX-License-Identifier: GPL-3.0-or-later
"""Carpeta de datos del usuario y configuración (settings.json).

- Windows: %APPDATA%\\CabreChess
- Otros / sin APPDATA: ~/.cabrechess
- Se puede forzar con la variable de entorno CABRECHESS_DATA_DIR.

settings.json (opcional):
    {"stockfish_path": "C:/ruta/a/stockfish.exe", "analysis_depth": 3, "sound": true,
     "board_theme": "marron", "ai_engine": "cabrechess"}
"sound": false silencia el juego (también se cambia con la tecla M).
"board_theme": marron / azul / verde / gris (también se cambia con la tecla T).
stockfish_path vacío (por defecto) = se usa solo el motor propio, dentro del
proceso. También se puede definir con la variable CABRECHESS_STOCKFISH.
"ai_engine": cabrechess / stockfish = rival en "Jugar contra IA". Stockfish solo
se usa si además hay stockfish_path (se elige en el menú).
"support_prompt_every": cada cuántas partidas terminadas aparece el aviso
discreto para apoyar en Ko-fi (por defecto 5; 0 = nunca). "support_games" es el
contador que lleva el juego.
"player_color": white / black / random = color con el que se juega contra la IA
(se elige en el menú o en Ajustes y se recuerda).
"time_control": control de tiempo "minutos+incremento" (por defecto "3+2"). Se
elige en el menú (1+0, 2+1, 3+2, 5+3, 10+5, 15+10) y se recuerda; a mano se puede
poner uno personalizado, por ejemplo "7+4" (1 a 180 minutos, 0 a 60 s).
"variant": standard / chess960 = variante de "Jugar contra IA" y "2 Jugadores"
(fila "Variante" del menú; se recuerda). En Chess960 cada partida nueva arranca
en una de las 960 posiciones al azar.
"window_size": [ancho, alto] de la ventana; el juego lo guarda solo al
redimensionarla y lo usa al abrir (null = según el escritorio).
"window_maximized": true si la ventana quedó maximizada.
"scale_mode": suave / nitido = cómo se escala el juego a la ventana ("nitido"
usa escalas enteras 1x/2x/3x, ideal para pantallas HiDPI/4K).
"language": es / en = idioma de la interfaz (fila "Idioma" de Ajustes; por
defecto "es").
"""
import json
import os
import sys
from pathlib import Path

AI_ENGINES = ("cabrechess", "stockfish")
PLAYER_COLORS = ("white", "black", "random")
VARIANTS = ("standard", "chess960")
DEFAULTS = {"stockfish_path": "", "analysis_depth": 3, "sound": True,
            "board_theme": "marron", "ai_engine": "cabrechess",
            "support_prompt_every": 5, "support_games": 0,
            "player_color": "white", "time_control": "3+2",
            "variant": "standard", "chess960_position": None,
            "window_size": None, "window_maximized": False, "scale_mode": "suave",
            "language": "es"}


def data_dir():
    override = os.environ.get("CABRECHESS_DATA_DIR")
    if override:
        return Path(override)
    appdata = os.environ.get("APPDATA")
    if sys.platform == "win32" and appdata:
        return Path(appdata) / "CabreChess"
    return Path.home() / ".cabrechess"


def settings_path():
    return data_dir() / "settings.json"


def load_settings(path=None):
    cfg = dict(DEFAULTS)
    path = Path(path) if path else settings_path()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            cfg.update({k: v for k, v in data.items() if k in DEFAULTS})
    except (OSError, ValueError):
        pass
    env = os.environ.get("CABRECHESS_STOCKFISH")
    if env:
        cfg["stockfish_path"] = env
    try:
        cfg["analysis_depth"] = max(1, min(5, int(cfg["analysis_depth"])))
    except (TypeError, ValueError):
        cfg["analysis_depth"] = DEFAULTS["analysis_depth"]
    cfg["sound"] = bool(cfg["sound"])
    from .constants import BOARD_THEMES
    if cfg["board_theme"] not in BOARD_THEMES:
        cfg["board_theme"] = DEFAULTS["board_theme"]
    if cfg["ai_engine"] not in AI_ENGINES:
        cfg["ai_engine"] = DEFAULTS["ai_engine"]
    if cfg["player_color"] not in PLAYER_COLORS:
        cfg["player_color"] = DEFAULTS["player_color"]
    if cfg["variant"] not in VARIANTS:
        cfg["variant"] = DEFAULTS["variant"]
    # Posición Chess960 fija (0-959) o None = al azar en cada partida
    pos = cfg["chess960_position"]
    if isinstance(pos, bool) or not isinstance(pos, int) or not 0 <= pos < 960:
        cfg["chess960_position"] = None
    from .clock import parse_time_control
    if parse_time_control(cfg["time_control"]) is None:
        cfg["time_control"] = DEFAULTS["time_control"]
    else:
        cfg["time_control"] = cfg["time_control"].strip()
    for key in ("support_prompt_every", "support_games"):
        try:
            cfg[key] = max(0, int(cfg[key]))
        except (TypeError, ValueError):
            cfg[key] = DEFAULTS[key]
    from .display import SCALE_MODES, parse_window_size
    size = parse_window_size(cfg["window_size"])
    cfg["window_size"] = list(size) if size else None
    cfg["window_maximized"] = cfg["window_maximized"] is True
    if cfg["scale_mode"] not in SCALE_MODES:
        cfg["scale_mode"] = DEFAULTS["scale_mode"]
    from .i18n import SUPPORTED_LANGUAGES
    if cfg["language"] not in SUPPORTED_LANGUAGES:
        cfg["language"] = DEFAULTS["language"]
    if not isinstance(cfg["stockfish_path"], str):
        cfg["stockfish_path"] = ""
    return cfg


def save_setting(key, value, path=None):
    """Guarda una sola clave en settings.json conservando el resto del archivo.
    Devuelve True si se pudo escribir."""
    path = Path(path) if path else settings_path()
    data = {}
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(loaded, dict):
            data = loaded
    except (OSError, ValueError):
        pass
    data[key] = value
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except OSError:
        return False
    return True
