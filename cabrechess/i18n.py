# SPDX-License-Identifier: GPL-3.0-or-later
"""Internacionalización (C7): textos de la interfaz en español e inglés.

Uso::

    from cabrechess.i18n import t, set_language
    set_language("en")
    t("menu.play_ai")                      # "Play vs AI"
    t("menu.ai_info", level=3, name="x")   # con formato

Si falta la traducción se usa el español y, si tampoco está, la propia clave.
El idioma se guarda en settings.json ("language": "es" / "en").
"""

DEFAULT_LANGUAGE = "es"
SUPPORTED_LANGUAGES = ["es", "en"]
LANGUAGE_NAMES = {"es": "Español", "en": "English"}

TEXTS = {
    # Ventana
    "app.title": {"es": "CabreChess", "en": "CabreChess"},
    # Menú principal
    "menu.subtitle": {"es": "by Federico Cabrera", "en": "by Federico Cabrera"},
    "menu.play_ai": {"es": "Jugar contra IA", "en": "Play vs AI"},
    "menu.pvp": {"es": "2 Jugadores (PvP)", "en": "2 Players (PvP)"},
    "menu.analysis": {"es": "Análisis", "en": "Analysis"},
    "menu.saved": {"es": "Partidas guardadas", "en": "Saved games"},
    "menu.load_pgn": {"es": "Cargar PGN", "en": "Load PGN"},
    "menu.load_fen": {"es": "Cargar FEN", "en": "Load FEN"},
    "menu.ai_level": {"es": "Nivel IA:", "en": "AI level:"},
    "menu.color": {"es": "Color (vs IA):", "en": "Color (vs AI):"},
    "menu.time": {"es": "Tiempo:", "en": "Time:"},
    "menu.variant": {"es": "Variante:", "en": "Variant:"},
    "menu.engine": {"es": "Rival IA:", "en": "AI opponent:"},
    "menu.settings": {"es": "Ajustes", "en": "Settings"},
    "menu.support": {"es": "Apoyar en Ko-fi", "en": "Support on Ko-fi"},
    "menu.puzzle": {"es": "Puzzle del día", "en": "Daily puzzle"},
    "menu.stats": {"es": "Estadísticas", "en": "Statistics"},
    "menu.ai_info": {"es": "IA nivel {level}: {name}", "en": "AI level {level}: {name}"},
    "menu.stockfish_info": {"es": "Stockfish nivel {level} (Skill Level {skill})",
                            "en": "Stockfish level {level} (Skill Level {skill})"},
    "menu.version": {"es": "v{version} — Motor: Minimax Alpha-Beta",
                     "en": "v{version} — Engine: Minimax Alpha-Beta"},
    "time.increment": {"es": "+{inc} s por jugada", "en": "+{inc} s per move"},
    "time.no_increment": {"es": "sin incremento", "en": "no increment"},
    # Opciones compartidas
    "color.white": {"es": "Blancas", "en": "White"},
    "color.black": {"es": "Negras", "en": "Black"},
    "color.random": {"es": "Azar", "en": "Random"},
    "variant.standard": {"es": "Clásico", "en": "Standard"},
    "variant.chess960": {"es": "Chess960", "en": "Chess960"},
    # Ajustes
    "settings.title": {"es": "Ajustes", "en": "Settings"},
    "settings.subtitle": {"es": "Se guardan solos en settings.json  ·  Esc para volver",
                          "en": "Saved automatically to settings.json  ·  Esc to go back"},
    "settings.board": {"es": "Tablero", "en": "Board"},
    "settings.sound": {"es": "Sonido", "en": "Sound"},
    "settings.sound_on": {"es": "Activado", "en": "On"},
    "settings.sound_off": {"es": "Silenciado", "en": "Muted"},
    "settings.color": {"es": "Color contra la IA", "en": "Color vs AI"},
    "settings.kofi": {"es": "Aviso de Ko-fi", "en": "Ko-fi reminder"},
    "settings.every": {"es": "Cada {n}", "en": "Every {n}"},
    "settings.never": {"es": "Nunca", "en": "Never"},
    "settings.scale": {"es": "Escalado", "en": "Scaling"},
    "settings.scale_smooth": {"es": "Suave", "en": "Smooth"},
    "settings.scale_sharp": {"es": "Nítido (HiDPI)", "en": "Sharp (HiDPI)"},
    "settings.language": {"es": "Idioma", "en": "Language"},
    "settings.engine": {"es": "Rival IA", "en": "AI opponent"},
    "settings.preview": {"es": "Vista previa", "en": "Preview"},
    "settings.back": {"es": "Volver al menú", "en": "Back to menu"},
    # Temas del tablero
    "theme.marron": {"es": "Marrón", "en": "Brown"},
    "theme.azul": {"es": "Azul", "en": "Blue"},
    "theme.verde": {"es": "Verde", "en": "Green"},
    "theme.gris": {"es": "Gris", "en": "Gray"},
}

_current = DEFAULT_LANGUAGE


def normalize_language(lang):
    """Devuelve un idioma soportado ("es" si no se reconoce)."""
    if isinstance(lang, str):
        lang = lang.strip().lower()[:2]
        if lang in SUPPORTED_LANGUAGES:
            return lang
    return DEFAULT_LANGUAGE


def set_language(lang):
    """Cambia el idioma activo. Devuelve el idioma que quedó."""
    global _current
    _current = normalize_language(lang)
    return _current


def get_language():
    return _current


def t(key, lang=None, **fmt):
    """Texto de ``key`` en el idioma activo (o ``lang``). Si falta, usa el
    español y, si tampoco está, la clave. ``fmt`` se aplica con str.format."""
    entry = TEXTS.get(key)
    if entry is None:
        text = key
    else:
        text = entry.get(lang or _current) or entry.get(DEFAULT_LANGUAGE) or key
    if fmt:
        try:
            text = text.format(**fmt)
        except (KeyError, IndexError, ValueError):
            pass
    return text
