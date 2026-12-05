# SPDX-License-Identifier: GPL-3.0-or-later
"""Exportación e importación de partidas en PGN / FEN.

chess.pgn se importa solo dentro de las funciones que lo necesitan: ese módulo
carga chess.engine, y no queremos eso al arrancar (Avast / tests sin procesos).
"""
import datetime
import io
from pathlib import Path

import chess

from .chess960 import fen_is_chess960
from .openings import opening_for_board

MODE_TAGS = {"pvp": "PvP", "vsai": "vs IA", "analysis": "Análisis"}

# Topes para lo que se importa (archivo .pgn, texto pegado o FEN). Una partida
# normal pesa unos pocos KB; con esto un archivo enorme o malicioso no cuelga
# la interfaz ni se come la memoria.
MAX_PGN_BYTES = 1_000_000       # 1 MB por archivo / texto
MAX_PGN_GAMES = 200             # partidas en un mismo archivo (se abre la primera)
MAX_PGN_PLIES = 1_000           # medias jugadas de la línea principal (500 jugadas)
MAX_FEN_LENGTH = 100            # el FEN legal más largo ronda los 90 caracteres
_FEN_CHARS = frozenset("pnbrqkPNBRQK12345678/ wb-abcdefghABCDEFGH0123456789")


def game_result(board):
    """Resultado PGN de la posición: 1-0, 0-1, 1/2-1/2 o * (en curso)."""
    if board.is_checkmate():
        return "0-1" if board.turn == chess.WHITE else "1-0"
    if board.is_stalemate() or board.is_insufficient_material():
        return "1/2-1/2"
    if board.is_seventyfive_moves() or board.is_fivefold_repetition():
        return "1/2-1/2"
    return "*"


def build_pgn(board, move_history_san, mode, white_name, black_name, now=None,
              result=None, termination=None, time_control=None, nags=None):
    """Arma el texto PGN con chess.pgn. Devuelve (pgn_text, date_str).

    `nags` ({ply: NAG}) agrega las marcas ?!, ?, ?? de la revisión."""
    import chess.pgn

    now = now or datetime.datetime.now()
    date_str = now.strftime("%Y.%m.%d")
    mode_tag = MODE_TAGS.get(mode, "?")
    result = result or game_result(board)

    game = chess.pgn.Game()
    game.headers["Event"] = f"CabreChess — {mode_tag}"
    game.headers["Site"] = "CabreChess by Federico Cabrera"
    game.headers["Date"] = date_str
    game.headers["White"] = white_name
    game.headers["Black"] = black_name
    game.headers["Result"] = result
    if time_control:
        game.headers["TimeControl"] = time_control
    if termination:
        game.headers["Termination"] = termination

    root = board.root()
    if root.chess960:
        # Chess960: Variant "Chess960" + FEN/SetUp siempre (también la 518, que
        # es la posición clásica pero con reglas de enroque 960).
        game.setup(root)
        game.headers["Variant"] = "Chess960"
    elif root.fen() != chess.STARTING_FEN:
        game.setup(root)
    if root.chess960 or root.fen() != chess.STARTING_FEN:
        # Orden de los headers como Lichess y el estándar PGN: Variant, SetUp
        # y después FEN (al final de la cabecera).
        for key in ("Variant", "SetUp", "FEN"):
            game.headers.pop(key, None)
        if root.chess960:
            game.headers["Variant"] = "Chess960"
        game.headers["SetUp"] = "1"
        game.headers["FEN"] = root.fen()

    node = game
    replay = root.copy(stack=False)
    moves = list(board.move_stack)
    if not moves and move_history_san:
        # Compatibilidad: callers que pasan solo SAN (tests de cabeceras).
        for san in move_history_san:
            move = replay.parse_san(san)
            node = node.add_variation(move)
            replay.push(move)
    else:
        for ply, move in enumerate(moves):
            if move not in replay.legal_moves:
                break
            node = node.add_variation(move)
            if nags and ply in nags:
                node.nags.add(nags[ply])
            replay.push(move)

    opening = opening_for_board(board if moves else replay)
    if opening:
        game.headers["ECO"] = opening[0]
        game.headers["Opening"] = opening[1]

    # Los NAG ($2, $4, $6) salen solo con comments=True; la partida no tiene comentarios
    exporter = chess.pgn.StringExporter(headers=True, variations=False, comments=bool(nags))
    pgn_text = game.accept(exporter)
    if not pgn_text.endswith("\n"):
        pgn_text += "\n"
    return pgn_text, date_str


def parse_pgn(text):
    """Parsea un PGN. Devuelve (game, None) o (None, mensaje_de_error)."""
    import chess.pgn

    if text is None or not str(text).strip():
        return None, "PGN vacío"
    text = str(text)
    if len(text.encode("utf-8", errors="replace")) > MAX_PGN_BYTES:
        return None, f"PGN demasiado grande (máx. {MAX_PGN_BYTES // 1_000_000} MB)"
    stream = io.StringIO(text)
    try:
        game = chess.pgn.read_game(stream)
        if game is None:
            return None, "PGN inválido"
        extra = 0
        while chess.pgn.skip_game(stream):
            extra += 1
            if extra >= MAX_PGN_GAMES:
                return None, f"El PGN tiene más de {MAX_PGN_GAMES} partidas"
    except (ValueError, RecursionError):
        return None, "PGN inválido"
    return game, None


def parse_fen(fen):
    """Valida un FEN. Devuelve (Board, None) o (None, mensaje_de_error)."""
    fen = " ".join(str(fen or "").split())     # espacios de más o saltos de línea
    if not fen:
        return None, "FEN vacío"
    if len(fen) > MAX_FEN_LENGTH:
        return None, f"FEN demasiado largo (máx. {MAX_FEN_LENGTH} caracteres)"
    if not set(fen) <= _FEN_CHARS:
        return None, "FEN inválido: caracteres no permitidos"
    try:
        board = chess.Board(fen)
        # FEN de Chess960 (torres/rey fuera de lugar o enroque tipo "HAha"):
        # se activan las reglas de enroque 960.
        if fen_is_chess960(board):
            board = chess.Board(fen, chess960=True)
    except ValueError as e:
        return None, f"FEN inválido: {e}"
    if not board.is_valid():
        return None, f"Posición imposible: {_status_reason(board.status())}"
    return board, None


def _status_reason(status):
    """Motivo legible de por qué una posición no es válida."""
    reasons = [
        (chess.STATUS_NO_WHITE_KING | chess.STATUS_NO_BLACK_KING, "falta un rey"),
        (chess.STATUS_TOO_MANY_KINGS, "hay más de un rey por color"),
        (chess.STATUS_TOO_MANY_WHITE_PAWNS | chess.STATUS_TOO_MANY_BLACK_PAWNS, "demasiados peones"),
        (chess.STATUS_PAWNS_ON_BACKRANK, "peones en la primera u octava fila"),
        (chess.STATUS_TOO_MANY_WHITE_PIECES | chess.STATUS_TOO_MANY_BLACK_PIECES, "demasiadas piezas"),
        (chess.STATUS_OPPOSITE_CHECK, "el bando que no mueve está en jaque"),
        (chess.STATUS_BAD_CASTLING_RIGHTS, "derechos de enroque imposibles"),
        (chess.STATUS_INVALID_EP_SQUARE, "casilla de captura al paso imposible"),
    ]
    for mask, text in reasons:
        if status & mask:
            return text
    return "jaque imposible"


def moves_from_game(game):
    """Jugadas legales de la línea principal, desde el tablero inicial del PGN."""
    board = game.board()
    moves = []
    for move in game.mainline_moves():
        if len(moves) >= MAX_PGN_PLIES or move not in board.legal_moves:
            break
        moves.append(move)
        board.push(move)
    return moves


def default_pgn_dir():
    home = Path.home()
    docs = home / "Documents"
    return (docs if docs.is_dir() else home) / "CabreChess"


def default_pgn_path(now=None, base_dir=None):
    now = now or datetime.datetime.now()
    base = Path(base_dir) if base_dir else default_pgn_dir()
    return base / f"CabreChess_{now.strftime('%Y%m%d_%H%M%S')}.pgn"


def write_pgn(pgn_text, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(pgn_text, encoding="utf-8")
    return path


def read_pgn_file(path, max_bytes=None):
    """Lee un .pgn con tope de tamaño. Devuelve (texto, None) o (None, error)."""
    max_bytes = MAX_PGN_BYTES if max_bytes is None else max_bytes
    path = Path(path)
    try:
        if not path.is_file():
            return None, "No es un archivo"
        if path.stat().st_size > max_bytes:
            return None, f"Archivo demasiado grande (máx. {max_bytes // 1_000_000 or 1} MB)"
        with path.open("rb") as fh:
            data = fh.read(max_bytes + 1)
    except OSError as e:
        return None, f"No se pudo leer: {e}"
    if len(data) > max_bytes:       # creció mientras se leía
        return None, f"Archivo demasiado grande (máx. {max_bytes // 1_000_000 or 1} MB)"
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = data.decode("latin-1")      # PGN viejos de ChessBase / Windows
    return text, None
