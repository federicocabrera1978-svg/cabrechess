# SPDX-License-Identifier: GPL-3.0-or-later
"""Capturas de la ventana redimensionable (A9), sin pantalla.

    SDL_VIDEODRIVER=dummy python tools/capturas_ventana.py

Renderiza el juego a distintos tamaños de ventana y guarda los PNG en
docs/screenshots/ (lo que se vería en la ventana real, barras negras incluidas).
"""
import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ["CABRECHESS_DATA_DIR"] = tempfile.mkdtemp(prefix="cabrechess-capturas-")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import chess  # noqa: E402
import pygame  # noqa: E402

import cabrechess  # noqa: E402

OUT = ROOT / "docs" / "screenshots"


def render(game, size, name):
    pygame.display.set_mode(size, pygame.RESIZABLE)
    game.on_resize(*size)
    game.draw()
    game.transition_start = None     # sin el velo de la transición
    game.draw()
    path = OUT / name
    pygame.image.save(pygame.display.get_surface(), str(path))
    print("guardada", path.relative_to(ROOT), size, "escala %.2f" % game.viewport()[0])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    game = cabrechess.CabreChess()
    game.start_game("analysis")
    for uci in ("e2e4", "e7e5", "g1f3", "b8c6", "f1c4", "g8f6"):
        move = chess.Move.from_uci(uci)
        game.move_history_san.append(game.board.san(move))
        game.board.push(move)
        game.move_history.append(uci)
    game.last_move = game.board.peek()
    game.user_shapes.toggle(game.shapes_key(), chess.F3, chess.G5, "green")
    game.user_shapes.toggle(game.shapes_key(), chess.F7, chess.F7, "red")
    render(game, (1440, 900), "ventana_1440x900.png")
    render(game, (880, 620), "ventana_880x620.png")
    game.mode = "settings"
    render(game, (1100, 780), "ventana_ajustes_escalado.png")


if __name__ == "__main__":
    main()
