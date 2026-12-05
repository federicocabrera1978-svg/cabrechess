# SPDX-License-Identifier: GPL-3.0-or-later
"""Chess960 completo: elegir la posición por número (0-959) o al azar desde el
menú, abrir Análisis en 960 y headers PGN/FEN correctos (Variant, SetUp, FEN)."""
import io
import json

import chess
import chess.pgn
import pytest

from cabrechess import chess960, i18n, settings
from cabrechess.chess960 import ensure_variant_header, position_number
from cabrechess.constants import WINDOW_W
from cabrechess.settings import load_settings


@pytest.fixture(autouse=True)
def _limpio():
    i18n.set_language("es")
    yield
    i18n.set_language("es")
    settings.save_setting("chess960_position", None)
    settings.save_setting("variant", "standard")
    settings.save_setting("language", "es")


def _variant_row(game):
    return next(r for r in game.menu_option_rows() if r[0] == "Variante:")


def _click_value(game, value):
    for _text, rect, _sel, v in _variant_row(game)[3]:
        if v == value:
            game.handle_menu_click(rect.center)
            return
    raise AssertionError(f"no está la opción {value}")


# ── settings ──
@pytest.mark.parametrize("raw, esperado", [
    (None, None), (0, 0), (518, 518), (959, 959),
    (960, None), (-1, None), ("12", None), (True, None), (3.5, None),
])
def test_settings_posicion_960(tmp_path, raw, esperado):
    p = tmp_path / "settings.json"
    p.write_text(json.dumps({"chess960_position": raw}), encoding="utf-8")
    assert load_settings(p)["chess960_position"] == esperado


def test_por_defecto_al_azar():
    assert settings.DEFAULTS["chess960_position"] is None


# ── elegir la posición ──
def test_set_posicion_valida_e_invalida(game):
    assert game.set_chess960_position(123, save=False) and game.chess960_position == 123
    assert game.set_chess960_position(" 959 ", save=False) and game.chess960_position == 959
    for malo in (960, -1, "abc", "", True, 1.5j):
        assert not game.set_chess960_position(malo, save=False)
    assert game.chess960_position == 959
    assert game.set_chess960_position(None, save=False) and game.chess960_position is None


def test_texto_del_dialogo(game):
    assert game.apply_chess960_position_text("42")
    assert game.chess960_position == 42 and game.pgn_saved_msg == "Chess960: posición 42"
    assert not game.apply_chess960_position_text("1000")
    assert game.chess960_position == 42
    assert game.pgn_saved_msg == "La posición tiene que ser un número de 0 a 959"


def test_selector_solo_aparece_en_960(game):
    game.set_variant("standard", save=False)
    assert len(_variant_row(game)[3]) == 2
    game.set_variant("chess960", save=False)
    opts = _variant_row(game)[3]
    assert [v for _t, _r, _s, v in opts][2:] == [("pos", "random"), ("pos", "prev"),
                                                  ("pos", "ask"), ("pos", "next")]
    # No se pisan y entran en la ventana
    rects = [r for _t, r, _s, _v in opts]
    for a, b in zip(rects, rects[1:]):
        assert a.right <= b.left
    assert rects[-1].right <= WINDOW_W - 20


def test_clicks_mas_menos_y_azar(game):
    game.set_variant("chess960", save=False)
    _click_value(game, ("pos", "next"))          # desde azar arranca en la 518
    assert game.chess960_position == 519
    _click_value(game, ("pos", "prev"))
    _click_value(game, ("pos", "prev"))
    assert game.chess960_position == 517
    assert load_settings()["chess960_position"] == 517
    game.set_chess960_position(0, save=False)
    _click_value(game, ("pos", "prev"))          # da la vuelta
    assert game.chess960_position == 959
    _click_value(game, ("pos", "random"))
    assert game.chess960_position is None and load_settings()["chess960_position"] is None
    label = next(t for t, _r, _s, v in _variant_row(game)[3] if v == ("pos", "ask"))
    assert label == "#—"
    game.set_chess960_position(7, save=False)
    label, sel = next((t, s) for t, _r, s, v in _variant_row(game)[3] if v == ("pos", "ask"))
    assert label == "#7" and sel


def test_click_en_el_numero_abre_el_dialogo(game, monkeypatch):
    llamado = []
    monkeypatch.setattr(game, "ask_chess960_position", lambda: llamado.append(1))
    game.set_variant("chess960", save=False)
    _click_value(game, ("pos", "ask"))
    assert llamado == [1]


@pytest.mark.parametrize("mode", ["pvp", "vsai", "analysis"])
def test_partida_nueva_en_la_posicion_elegida(game, mode):
    game.set_variant("chess960", save=False)
    game.set_chess960_position(237, save=False)
    game.player_color_choice = "white"
    game.start_game(mode)
    game.cancel_ai_search()
    assert game.board.chess960 and position_number(game.board) == 237
    assert game.board.fen() == chess.Board.from_chess960_pos(237).fen()
    game.reset_game()                            # "Nueva partida": la misma posición
    game.cancel_ai_search()
    assert position_number(game.board) == 237


def test_al_azar_varia(game):
    game.set_variant("chess960", save=False)
    game.set_chess960_position(None, save=False)
    vistas = set()
    for _ in range(12):
        game.start_game("pvp")
        vistas.add(position_number(game.board))
    assert len(vistas) > 1


def test_info_del_menu_muestra_la_posicion(game):
    game.set_variant("chess960", save=False)
    game.set_chess960_position(518, save=False)
    game.draw()
    i18n.set_language("en")
    labels = [t for t, _r, _s, _v in _variant_row_en(game)[3]]
    assert "Random" in labels and "#518" in labels
    game.draw()


def _variant_row_en(game):
    return next(r for r in game.menu_option_rows() if r[0] == "Variant:")


# ── Análisis 960 desde el menú ──
def test_boton_analisis_del_menu_abre_960(game):
    game.set_variant("chess960", save=False)
    game.set_chess960_position(100, save=False)
    game.mode = "menu"
    rect = next(r for _l, _i, action, _c, r in game.menu_main_buttons() if action == "analysis")
    game.handle_menu_click(rect.center)
    assert game.mode == "analysis"
    assert game.board.chess960 and position_number(game.board) == 100
    assert not game.use_timer
    move = next(iter(game.board.legal_moves))
    game.execute_move(move)
    game.update()
    res = game.get_analyzer().wait(game.board, timeout=60)
    assert res is not None and res.move in game.board.legal_moves
    game.draw()


def test_analisis_clasico_si_la_variante_es_clasica(game):
    game.set_variant("standard", save=False)
    game.start_game("analysis")
    assert not game.board.chess960 and game.board.fen() == chess.STARTING_FEN


# ── headers PGN / FEN ──
def _headers(text):
    return chess.pgn.read_game(io.StringIO(text)).headers


def test_pgn_del_analisis_960_tiene_variant_setup_y_fen(game):
    game.set_variant("chess960", save=False)
    game.set_chess960_position(237, save=False)
    game.start_game("analysis")
    for uci in ("h2h3", "d7d6"):
        game.execute_move(chess.Move.from_uci(uci))
    text, _ = game.build_pgn()
    h = _headers(text)
    start = chess.Board.from_chess960_pos(237)
    assert h["Variant"] == "Chess960" and h["SetUp"] == "1"
    assert h["FEN"] == start.fen()
    assert "Análisis" in h["Event"]
    # Orden: Variant, SetUp, FEN (estándar PGN y Lichess)
    keys = list(h.keys())
    assert keys.index("Variant") < keys.index("SetUp") < keys.index("FEN")
    # Ida y vuelta
    assert game.load_pgn_text(text)
    assert position_number(game.board) == 237 and len(game.board.move_stack) == 2


def test_fen_copiado_de_una_960_se_vuelve_a_cargar(game, monkeypatch):
    copiado = []
    monkeypatch.setattr("cabrechess.ui.copy_text", lambda s: copiado.append(s) or True)
    game.set_variant("chess960", save=False)
    game.set_chess960_position(0, save=False)      # BBQNNRKR: torres fuera de lugar
    game.start_game("analysis")
    fen = game.copy_fen()
    assert copiado == [fen]
    assert game.load_fen_text(fen)
    assert game.board.chess960 and game.board.fen() == chess.Board.from_chess960_pos(0).fen()


def test_pgn_sin_variant_pero_con_fen_960_se_corrige():
    start = chess.Board.from_chess960_pos(237)
    text = f'[Event "x"]\n[SetUp "1"]\n[FEN "{start.fen()}"]\n\n1. h3 d6 *\n'
    fixed = ensure_variant_header(text)
    assert '[Variant "Chess960"]' in fixed
    game = chess.pgn.read_game(io.StringIO(fixed))
    assert game.board().chess960 and position_number(game.board()) == 237


def test_pgn_sin_variant_con_fen_shredder_se_corrige():
    shredder = chess.Board.from_chess960_pos(237).shredder_fen()
    text = f'[FEN "{shredder}"]\n[SetUp "1"]\n\n*\n'
    assert '[Variant "Chess960"]' in ensure_variant_header(text)


@pytest.mark.parametrize("text", [
    '[Event "x"]\n\n1. e4 *\n',                                    # sin FEN
    f'[FEN "{chess.STARTING_FEN}"]\n\n1. e4 *\n',                  # FEN clásico
    '[Variant "Chess960"]\n[FEN "x"]\n\n*\n',                      # ya tiene Variant
    '1. e4 e5 *\n',                                                # sin headers
    '[FEN "no es un fen"]\n\n*\n',
])
def test_pgn_que_no_hay_que_tocar(text):
    assert ensure_variant_header(text) == text


def test_cargar_pgn_de_otro_programa_en_la_app(game):
    start = chess.Board.from_chess960_pos(237)
    b = start.copy()
    for uci in "h2h3 d7d6 f1g3 c8d7 g1h2 e7e5 e2e4 d8e7 e1h1".split():
        b.push_uci(uci)
    text, _ = chess960_pgn_without_variant(b)
    assert game.load_pgn_text(text)
    assert game.board.chess960 and game.move_history_san[-1] == "O-O"


def chess960_pgn_without_variant(board):
    from cabrechess.pgn import build_pgn
    text, date = build_pgn(board, [], "pvp", "A", "B", result="*")
    return text.replace('[Variant "Chess960"]\n', ""), date


def test_new_board_acepta_las_960_posiciones():
    for n in (0, 518, 959):
        assert position_number(chess960.new_board(n)) == n
