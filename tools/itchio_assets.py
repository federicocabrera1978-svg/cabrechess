# SPDX-License-Identifier: GPL-3.0-or-later
"""Imágenes para la página de itch.io, generadas sin pantalla.

    SDL_VIDEODRIVER=dummy python tools/itchio_assets.py

Requiere Pillow. Escribe en docs/itchio/:
- ``cover.png`` (630x500, la portada que pide itch.io);
- ``screenshots/01..06*.png`` (1100x780, la ventana del juego en inglés).
"""
import datetime
import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ["CABRECHESS_DATA_DIR"] = tempfile.mkdtemp(prefix="cabrechess-itchio-")
os.environ.pop("CABRECHESS_STOCKFISH", None)
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import chess  # noqa: E402
import pygame  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import cabrechess  # noqa: E402
from cabrechess.constants import BG_COLOR, BOARD_X, BOARD_Y, SQUARE_SIZE  # noqa: E402

OUT = ROOT / "docs" / "itchio"
SHOTS = OUT / "screenshots"
COVER_SIZE = (630, 500)
ACCENT = (138, 196, 33)


def _english(game):
    """Inglés si el juego ya tiene i18n (C7); si no, queda en castellano."""
    try:
        from cabrechess import i18n
        i18n.set_language("en")
    except ImportError:
        pass


def _settle(game):
    game.draw()
    game.transition_start = None
    game.draw()


def _surface_to_image(surf):
    return Image.frombytes("RGB", surf.get_size(), pygame.image.tostring(surf, "RGB"))


def _play(game, ucis):
    for u in ucis:
        game.execute_move(chess.Move.from_uci(u))
        game.cancel_ai_search()
    game.anim_move = None
    game.anim_plan = None


def _font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", "arialbd.ttf" if bold else "arial.ttf"]
    for name in names:
        for folder in ("/usr/share/fonts/truetype/dejavu", "C:/Windows/Fonts", "/Library/Fonts"):
            path = Path(folder) / name
            if path.is_file():
                return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def board_image(game):
    """Recorte del tablero (8x8 casillas) de la pantalla actual."""
    side = SQUARE_SIZE * 8
    img = _surface_to_image(game.screen)
    return img.crop((BOARD_X, BOARD_Y, BOARD_X + side, BOARD_Y + side))


def make_cover(board):
    w, h = COVER_SIZE
    cover = Image.new("RGB", COVER_SIZE, BG_COLOR)
    draw = ImageDraw.Draw(cover)
    banner = Image.open(ROOT / "cabrechess" / "assets" / "logo" / "banner.png").convert("RGBA")
    bw = 560
    banner = banner.resize((bw, round(banner.height * bw / banner.width)), Image.LANCZOS)
    cover.paste(banner, ((w - bw) // 2, 14), banner)
    size = 300
    b = board.resize((size, size), Image.LANCZOS)
    bx, by = 34, h - size - 28
    draw.rectangle((bx - 4, by - 4, bx + size + 3, by + size + 3), outline=ACCENT, width=3)
    cover.paste(b, (bx, by))
    tx = bx + size + 26
    title = _font(26, bold=True)
    item = _font(19)
    small = _font(14)
    draw.text((tx, by + 2), "Desktop chess", font=title, fill=(240, 240, 240))
    draw.text((tx, by + 34), "inspired by Lichess", font=item, fill=ACCENT)
    bullets = ["AI with 6 levels", "Analysis + eval graph", "Daily puzzles", "Chess960",
               "Clocks & PGN", "Windows · macOS · Linux"]
    for i, text in enumerate(bullets):
        y = by + 80 + i * 32
        draw.ellipse((tx, y + 7, tx + 9, y + 16), fill=ACCENT)
        draw.text((tx + 18, y), text, font=item, fill=(220, 220, 215))
    draw.text((tx, h - 44), "Free & open source (GPL-3.0)", font=small, fill=(150, 150, 140))
    cover.save(OUT / "cover.png", optimize=True)
    print("portada", (OUT / "cover.png").relative_to(ROOT), cover.size)


def save_shot(game, name):
    _settle(game)
    path = SHOTS / name
    pygame.image.save(game.screen, str(path))
    print("captura", path.relative_to(ROOT))


def main():
    SHOTS.mkdir(parents=True, exist_ok=True)
    game = cabrechess.CabreChess()
    _english(game)

    game.mode = "menu"
    save_shot(game, "01_menu.png")

    game.player_color_choice = "white"
    game.start_game("vsai")
    game.cancel_ai_search()
    _play(game, ["e2e4", "c7c5", "g1f3", "d7d6", "d2d4", "c5d4", "f3d4", "g8f6", "b1c3", "a7a6"])
    game.user_shapes.toggle(game.shapes_key(), chess.C1, chess.E3, "green")
    save_shot(game, "02_vs_ai.png")
    cover_board = board_image(game)

    game.start_game("analysis")
    _play(game, ["e2e4", "e7e5", "g1f3", "b8c6", "f1b5", "a7a6", "b5a4", "g8f6", "e1g1"])
    game.update()
    game.get_analyzer().wait(game.board, timeout=60)
    game.update()
    save_shot(game, "03_analysis.png")

    game.open_puzzle(daily=True, today=datetime.date(2026, 12, 5))
    save_shot(game, "04_puzzle.png")

    from cabrechess.chess960 import new_board
    game.start_game("pvp")
    game.board = new_board(237)
    game.move_history_san = []
    _play(game, ["h2h3", "d7d6", "f1g3", "c8d7", "g1h2", "e7e5", "e2e4", "d8e7"])
    save_shot(game, "05_chess960.png")

    game.start_game("pvp")
    _play(game, ["f2f3", "e7e5", "g2g4", "d8h4"])
    game.game_over_panel = True
    game.support_prompt = False
    save_shot(game, "06_checkmate.png")

    make_cover(cover_board)


if __name__ == "__main__":
    main()
