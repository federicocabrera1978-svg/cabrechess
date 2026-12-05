# SPDX-License-Identifier: GPL-3.0-or-later
"""Topes y validación de lo que entra desde afuera: PGN, FEN y la ruta de
Stockfish. Un archivo enorme, un FEN basura o una ruta rara no tienen que
colgar ni romper la app: se rechazan con un mensaje claro."""
import os
import sys
from pathlib import Path

import chess
import pytest

from cabrechess import pgn
from cabrechess.engine_path import (MAX_ENGINE_PATH_LENGTH, EnginePathError,
                                    engine_command, validate_engine_path)
from cabrechess.pgn import (MAX_FEN_LENGTH, MAX_PGN_BYTES, MAX_PGN_GAMES,
                            MAX_PGN_PLIES, moves_from_game, parse_fen, parse_pgn,
                            read_pgn_file)

UNA = '[Event "x"]\n[Result "*"]\n\n1. e4 e5 2. Nf3 *\n\n'


# --- PGN -----------------------------------------------------------------

def test_pgn_normal_sigue_andando():
    game, err = parse_pgn(UNA)
    assert err is None and [m.uci() for m in game.mainline_moves()] == ["e2e4", "e7e5", "g1f3"]


def test_pgn_con_varias_partidas_abre_la_primera():
    game, err = parse_pgn(UNA * 5)
    assert err is None and game.headers["Event"] == "x"


def test_pgn_con_demasiadas_partidas_se_rechaza():
    game, err = parse_pgn(UNA * (MAX_PGN_GAMES + 1))
    assert game is None and str(MAX_PGN_GAMES) in err
    # justo en el tope, se acepta
    assert parse_pgn(UNA * MAX_PGN_GAMES)[1] is None


def test_pgn_demasiado_grande_se_rechaza():
    texto = UNA + "{" + "a" * MAX_PGN_BYTES + "}"
    game, err = parse_pgn(texto)
    assert game is None and "demasiado grande" in err


def test_pgn_vacio_o_basura():
    assert parse_pgn("")[1] == "PGN vacío"
    assert parse_pgn(None)[1] == "PGN vacío"
    game, err = parse_pgn("\x00\x01 no es un pgn")
    assert err is None or game is None      # nunca lanza


def test_moves_from_game_respeta_el_tope_de_jugadas():
    import chess.pgn
    game = chess.pgn.Game()
    node = game
    board = chess.Board()
    ida = [chess.Move.from_uci(u) for u in ("g1f3", "g8f6", "f3g1", "f6g8")]
    for i in range(MAX_PGN_PLIES + 40):
        move = ida[i % 4]
        node = node.add_variation(move)
        board.push(move)
    assert len(moves_from_game(game)) == MAX_PGN_PLIES


def test_read_pgn_file_tope_de_tamanio(tmp_path):
    f = tmp_path / "grande.pgn"
    f.write_bytes(b"x" * 2048)
    text, err = read_pgn_file(f, max_bytes=1024)
    assert text is None and "demasiado grande" in err
    assert read_pgn_file(f, max_bytes=4096)[1] is None


def test_read_pgn_file_no_es_archivo_o_no_existe(tmp_path):
    assert read_pgn_file(tmp_path)[1] == "No es un archivo"
    assert read_pgn_file(tmp_path / "no.pgn")[1] == "No es un archivo"


def test_read_pgn_file_latin1_y_bom(tmp_path):
    f = tmp_path / "viejo.pgn"
    f.write_bytes('[White "Peña"]\n\n1. e4 *\n'.encode("latin-1"))
    text, err = read_pgn_file(f)
    assert err is None and "Peña" in text
    f.write_bytes("\ufeff[White \"Ñandú\"]\n\n1. e4 *\n".encode("utf-8"))
    text, err = read_pgn_file(f)
    assert err is None and text.startswith("[White")


def test_cargar_pgn_gigante_desde_la_ui_muestra_toast(game):
    assert game.load_pgn_text(UNA * (MAX_PGN_GAMES + 1)) is False
    assert "partidas" in game.pgn_saved_msg


# --- FEN -----------------------------------------------------------------

def test_fen_normal_y_con_espacios_de_mas():
    board, err = parse_fen("  rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR   b KQkq -  0 1\n")
    assert err is None and board.turn == chess.BLACK


def test_fen_demasiado_largo():
    board, err = parse_fen(chess.STARTING_FEN + " " + "1" * MAX_FEN_LENGTH)
    assert board is None and "demasiado largo" in err


@pytest.mark.parametrize("fen", ["rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1; rm -rf",
                                 "<script>", "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1\x00"])
def test_fen_con_caracteres_raros(fen):
    board, err = parse_fen(fen)
    assert board is None and "caracteres" in err


@pytest.mark.parametrize("fen, motivo", [
    ("8/8/8/8/8/8/8/8 w - - 0 1", "rey"),                       # sin reyes
    ("4k3/8/8/8/8/8/8/KK6 w - - 0 1", "más de un rey"),
    ("P3k3/8/8/8/8/8/8/4K3 w - - 0 1", "peones"),
    ("4k3/8/8/8/8/8/4Q3/4K3 w - - 0 1", "jaque"),               # negras en jaque y mueven blancas
])
def test_fen_posicion_imposible(fen, motivo):
    board, err = parse_fen(fen)
    assert board is None and err.startswith("Posición imposible") and motivo in err


def test_fen_chess960_sigue_valido():
    board, err = parse_fen("bqnbrkrn/pppppppp/8/8/8/8/PPPPPPPP/BQNBRKRN w GEge - 0 1")
    assert err is None and board.chess960


def test_cargar_fen_invalido_desde_la_ui(game):
    assert game.load_fen_text("8/8/8/8/8/8/8/8 w - - 0 1") is False
    assert "Posición imposible" in game.pgn_saved_msg


def test_topes_razonables():
    assert MAX_PGN_BYTES == pgn.MAX_PGN_BYTES >= 100_000
    assert len("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 100 200") < MAX_FEN_LENGTH


# --- Ruta de Stockfish ---------------------------------------------------

def _ejecutable(tmp_path, name="stockfish", modo=0o755):
    exe = tmp_path / name
    exe.write_text("#!/bin/sh\n", encoding="utf-8")
    os.chmod(exe, modo)
    return exe


@pytest.mark.skipif(sys.platform.startswith("win"), reason="permisos POSIX")
def test_ruta_valida_devuelve_absoluta(tmp_path):
    exe = _ejecutable(tmp_path)
    assert validate_engine_path(str(exe)) == str(exe)
    assert engine_command(str(exe)) == [str(exe)]


@pytest.mark.skipif(sys.platform.startswith("win"), reason="permisos POSIX")
def test_ruta_sin_permiso_de_ejecucion(tmp_path):
    exe = _ejecutable(tmp_path, modo=0o644)
    with pytest.raises(EnginePathError, match="permiso de ejecución"):
        validate_engine_path(str(exe))


@pytest.mark.skipif(sys.platform.startswith("win"), reason="symlinks POSIX")
def test_symlink_a_ejecutable_se_acepta_sin_resolver(tmp_path):
    exe = _ejecutable(tmp_path)
    link = tmp_path / "sf"
    link.symlink_to(exe)
    assert validate_engine_path(str(link)) == str(link)


@pytest.mark.skipif(sys.platform.startswith("win"), reason="PATH POSIX")
def test_nombre_suelto_se_busca_en_el_path(tmp_path, monkeypatch):
    exe = _ejecutable(tmp_path, "mi-stockfish")
    monkeypatch.setenv("PATH", str(tmp_path))
    assert validate_engine_path("mi-stockfish") == str(exe)


def test_ruta_inexistente(tmp_path):
    with pytest.raises(EnginePathError, match="No existe"):
        validate_engine_path(str(tmp_path / "no-existe.exe"))


def test_ruta_que_es_carpeta(tmp_path):
    with pytest.raises(EnginePathError, match="no es un archivo"):
        validate_engine_path(str(tmp_path))


@pytest.mark.parametrize("ruta", ["", "   ", "a\x00b", "stock\nfish", "x" * (MAX_ENGINE_PATH_LENGTH + 1), 42, None])
def test_ruta_vacia_rara_o_larga(ruta):
    with pytest.raises(EnginePathError):
        validate_engine_path(ruta)


def test_en_windows_tiene_que_ser_exe(tmp_path):
    bat = tmp_path / "stockfish.bat"
    bat.write_text("@echo off\n", encoding="utf-8")
    with pytest.raises(EnginePathError, match=r"\.exe"):
        validate_engine_path(str(bat), platform="win32")
    exe = tmp_path / "stockfish.exe"
    exe.write_bytes(b"MZ")
    assert validate_engine_path(str(exe), platform="win32") == str(exe)


def test_lista_de_argumentos_valida_el_ejecutable():
    fake = str(Path(__file__).with_name("fake_uci.py"))
    assert engine_command([sys.executable, fake]) == [os.path.abspath(sys.executable), fake]
    with pytest.raises(EnginePathError):
        engine_command([])
    with pytest.raises(EnginePathError):
        engine_command([sys.executable, "bad\x00arg"])


def test_ruta_invalida_es_oserror():
    # Los manejadores existentes (OSError / Exception) la atrapan y siguen con el motor propio.
    assert issubclass(EnginePathError, OSError)


def test_backend_con_ruta_invalida_cae_al_motor_propio(tmp_path):
    from cabrechess.analysis import Analyzer
    a = Analyzer(depth=1, stockfish_path=str(tmp_path))      # una carpeta
    res = a.analyse_now(chess.Board())
    assert res.engine == "CabreChess" and "no es un archivo" in a.error


def test_rival_con_ruta_invalida_avisa_y_juega_el_motor_propio(game, tmp_path):
    import time
    game.stockfish_path = str(tmp_path)          # carpeta, no ejecutable
    game.ai_engine = "stockfish"
    game.ai_level = 1
    game.player_color_choice = "black"
    game.start_game("vsai")
    end = time.time() + 20
    while time.time() < end:
        with game.ai_lock:
            ready = game.ai_move_ready
        if ready:
            game.ai_move()
            break
        time.sleep(0.02)
    assert len(game.board.move_stack) == 1
    assert game.sf_failed and game.sf_bad_path
    assert game.pgn_saved_msg == "Ruta de Stockfish inválida: juega el motor propio"
