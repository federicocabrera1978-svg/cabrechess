# SPDX-License-Identifier: GPL-3.0-or-later
"""C7 parte 2: partida, análisis, puzzles, estadísticas, diálogos y el resto
del menú en inglés.

Se reemplazan las fuentes por un "espía" que anota cada texto dibujado y se
recorren las pantallas en inglés: no tiene que quedar ninguna palabra en
castellano. Además se chequea que cada clave tenga los dos idiomas y que las
tablas de datos (niveles, temas, aperturas, finales) estén traducidas."""
import chess
import pytest

from cabrechess import i18n, settings
from cabrechess.endings import _TEXTS as END_TEXTS
from cabrechess.endings import end_message, end_title
from cabrechess.engine import AI_LEVELS
from cabrechess.openings import OPENINGS, opening_label
from cabrechess.puzzles import THEME_NAMES

# Palabras que delatan un texto sin traducir (en inglés no aparecen nunca).
SPANISH = ["Jugar", "Jugador", "Partida", "partida", "Blancas", "Negras", "blancas", "negras",
           "Tablas", "Aficionado", "Principiante", "Movimientos", "Turno", "Ajustes", "Volver",
           "nivel", "Nivel", "Análisis", "Guardar", "Cargar", "Rival", "Puntaje", "Victoria",
           "Derrota", "Pista", "Racha", "Temas", "Defensa", "Apertura", "Gambito", "Promoción",
           "Abandonar", "Cancelar", "Evaluación", "Mejor:", "pensando", "Resultado", "jugada"]
SPANISH_CHARS = "áéíóúñ¿¡"


@pytest.fixture(autouse=True)
def _idioma_limpio():
    i18n.set_language("es")
    yield
    i18n.set_language("es")
    settings.save_setting("language", "es")


class _Spy:
    """Envuelve una fuente de pygame y anota lo que se dibuja."""

    def __init__(self, font, log):
        self._font, self._log = font, log

    def render(self, text, *args, **kwargs):
        self._log.append(str(text))
        return self._font.render(text, *args, **kwargs)

    def __getattr__(self, name):
        return getattr(self._font, name)


def _spy(game):
    log = []
    for name in ("font_tiny", "font_small", "font_med", "font_large", "font_xl", "font_title"):
        setattr(game, name, _Spy(getattr(game, name), log))
    return log


def _spanish_in(texts):
    bad = []
    for text in texts:
        if "Grünfeld" in text or "Réti" in text:      # nombres propios
            continue
        if any(w in text for w in SPANISH) or any(c in text for c in SPANISH_CHARS):
            bad.append(text)
    return bad


def _play(game, ucis):
    for u in ucis:
        game.execute_move(chess.Move.from_uci(u))


# --- claves y tablas -----------------------------------------------------

def test_cada_clave_tiene_texto_en_los_dos_idiomas():
    assert len(i18n.TEXTS) > 200
    for key, entry in i18n.TEXTS.items():
        assert set(entry) == set(i18n.SUPPORTED_LANGUAGES), key
        for lang in i18n.SUPPORTED_LANGUAGES:
            assert isinstance(entry[lang], str) and entry[lang].strip(), (key, lang)


def test_los_formatos_usan_los_mismos_campos_en_los_dos_idiomas():
    import string
    fields = lambda s: sorted(f for _l, f, _s, _c in string.Formatter().parse(s) if f)
    for key, entry in i18n.TEXTS.items():
        assert fields(entry["es"]) == fields(entry["en"]), key


def test_niveles_traducidos():
    for lvl, cfg in AI_LEVELS.items():
        assert i18n.t(f"level.{lvl}", lang="es") == cfg["name"]
    i18n.set_language("en")
    assert i18n.level_name(3) == "Amateur"
    assert i18n.level_name(99) == "Amateur"         # desconocido: nivel 3


def test_temas_de_puzzles_traducidos():
    assert set(THEME_NAMES) == set(i18n.THEME_NAMES_EN)
    i18n.set_language("en")
    assert i18n.theme_name("fork", THEME_NAMES["fork"]) == "fork"
    i18n.set_language("es")
    assert i18n.theme_name("fork", THEME_NAMES["fork"]) == "ataque doble"


def test_aperturas_traducidas():
    names = {name for _eco, name, _moves in OPENINGS}
    assert names <= set(i18n.OPENING_NAMES_EN)
    board = chess.Board()
    for san in ("e4", "c5"):
        board.push_san(san)
    assert opening_label(board) == "B20 · Defensa Siciliana"
    i18n.set_language("en")
    assert opening_label(board) == "B20 · Sicilian Defense"


def test_finales_traducidos():
    for term in END_TEXTS:
        assert f"end.{term}" in i18n.TEXTS, term
    assert end_title("checkmate", "1-0") == "¡Jaque mate! Ganan las blancas"
    i18n.set_language("en")
    assert end_title("checkmate", "1-0") == "Checkmate! White wins"
    assert end_title("resign", "0-1") == "Black wins by resignation"
    assert end_message("timeout_draw", "1/2-1/2").split("\n")[1:] == [
        "Draw on time", "Time ran out, but the opponent lacks mating material"]
    assert end_message("stalemate", "1/2-1/2").endswith("Result: 1/2-1/2")


def test_categorias_de_tiempo_y_variante():
    from cabrechess.chess960 import new_board, variant_label
    from cabrechess.clock import time_category
    assert time_category(60, 0) == "Bala"
    i18n.set_language("en")
    assert [time_category(*v) for v in ((60, 0), (180, 2), (600, 5), (1800, 0))] == [
        "Bullet", "Blitz", "Rapid", "Classical"]
    assert variant_label(new_board(237)) == "Chess960 · position 237"


# --- pantallas en inglés -------------------------------------------------

def test_menu_en_ingles_sin_aficionado(game):
    i18n.set_language("en")
    log = _spy(game)
    game.ai_level = 3
    game.draw()
    assert any("Amateur" in x for x in log)
    assert _spanish_in(log) == []


def test_partida_contra_la_ia_en_ingles(game):
    i18n.set_language("en")
    game.player_color_choice = "white"
    game.use_timer = True
    game.start_game("vsai")
    game.cancel_ai_search()
    _play(game, ["e2e4"])
    game.cancel_ai_search()
    _play(game, ["c7c5"])
    log = _spy(game)
    game.draw()
    game.ai_thinking = True
    game.draw_thinking()
    game.ai_thinking = False
    game.ask_resign()
    game.draw()
    assert "Resign the game?" in log and "White loses the game" in log
    assert any("Sicilian Defense" in x for x in log)
    assert _spanish_in(log) == []
    game.close_confirm()


def test_pvp_tablas_y_fin_en_ingles(game):
    i18n.set_language("en")
    game.start_game("pvp")
    log = _spy(game)
    game.offer_draw()
    game.draw()
    assert "White offers a draw" in log and "Does Black accept?" in log
    game.close_confirm()
    _play(game, ["f2f3", "e7e5", "g2g4", "d8h4"])      # mate del loco
    assert game.game_over
    game.game_over_panel = True
    game.support_prompt = True
    game.draw()
    assert "Checkmate! Black wins" in log
    assert "Save PGN" in log and "New game" in log
    game.close_game_over_panel()
    game.draw()
    assert _spanish_in(log) == []


def test_analisis_en_ingles(game):
    i18n.set_language("en")
    game.start_game("analysis")
    _play(game, ["d2d4", "d7d5"])
    log = _spy(game)
    game.draw()
    assert "Analysis" in log
    assert _spanish_in(log) == []


def test_partidas_guardadas_en_ingles(game):
    game.start_game("pvp")
    _play(game, ["e2e4", "c7c5", "f2f3", "e7e5", "g2g4", "d8h4"])    # se guarda sola
    i18n.set_language("en")
    game.open_saved_games()
    assert game.saved_games
    log = _spy(game)
    game.draw()
    assert "Saved games" in log
    assert _spanish_in(log) == []


def test_puzzle_en_ingles(game):
    i18n.set_language("en")
    assert game.open_puzzle()
    log = _spy(game)
    game.draw()
    assert any(x in log for x in ("White to move", "Black to move"))
    assert "Hint" in log and "Show solution" in log
    assert _spanish_in(log) == []


def test_estadisticas_en_ingles(game):
    i18n.set_language("en")
    game.open_stats()
    log = _spy(game)
    game.draw()
    assert "Statistics" in log and "By AI level" in log and "Amateur" in log
    assert _spanish_in(log) == []


def test_promocion_en_ingles(game):
    i18n.set_language("en")
    game.start_game("pvp")
    game.board = chess.Board("8/P6k/8/8/8/8/8/K7 w - - 0 1")
    game.promotion_pending = [m for m in game.board.legal_moves if m.promotion]
    log = _spy(game)
    game.draw()
    assert "Promotion" in log
    game.promotion_pending = None


def test_toasts_en_ingles(game):
    i18n.set_language("en")
    game.toggle_sound()
    assert game.pgn_saved_msg in ("Sound on", "Sound muted")
    game.toggle_sound()
    game.cycle_board_theme()
    assert game.pgn_saved_msg.startswith("Board: ")
    assert _spanish_in([game.pgn_saved_msg]) == []


def test_en_espanol_no_cambia_nada(game):
    log = _spy(game)
    game.ai_level = 3
    game.draw()
    assert any("Aficionado" in x for x in log)
