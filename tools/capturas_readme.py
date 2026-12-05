# SPDX-License-Identifier: GPL-3.0-or-later
"""GIF animado y capturas del README, generados sin pantalla.

    SDL_VIDEODRIVER=dummy python tools/capturas_readme.py

Requiere Pillow (``pip install pillow``) y, opcional, ffmpeg en el PATH (da un
GIF más chico y con mejor paleta). Escribe:

- ``docs/cabrechess.gif``: una partida corta contra la IA con clics, jugadas
  legales, animación de las piezas y el cartel de jaque mate (< 5 MB).
- ``docs/screenshots/{menu,partida,vs_ia_negras,tiempo_agotado,chess960,
  estadisticas,puzzle_del_dia,analisis}.png``.

Todo es determinista: no depende de la hora ni del azar (salvo el puzzle del
día, que se fija a una fecha).
"""
import datetime
import os
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ["CABRECHESS_DATA_DIR"] = tempfile.mkdtemp(prefix="cabrechess-readme-")
os.environ.pop("CABRECHESS_STOCKFISH", None)
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import chess  # noqa: E402
import pygame  # noqa: E402

import cabrechess  # noqa: E402
from cabrechess import stats  # noqa: E402

SHOTS = ROOT / "docs" / "screenshots"
GIF = ROOT / "docs" / "cabrechess.gif"
GIF_WIDTH = 720           # px; la ventana del juego es 1024x726
GIF_FPS = 12
MAX_GIF_BYTES = 5 * 1024 * 1024


def settle(game):
    """Dibuja sin el velo de transición."""
    game.draw()
    game.transition_start = None
    game.draw()


def save(game, name):
    settle(game)
    path = SHOTS / name
    pygame.image.save(game.screen, str(path))
    print("captura", path.relative_to(ROOT))


def play(game, ucis):
    for u in ucis:
        game.execute_move(chess.Move.from_uci(u))
        game.cancel_ai_search()
    game.anim_move = None
    game.anim_plan = None


# ── GIF ──────────────────────────────────────────────────────────────────────
class Recorder:
    def __init__(self, game):
        self.game, self.frames = game, []

    def frame(self, repeat=1):
        self.game.draw()
        surf = self.game.screen.copy()
        for _ in range(repeat):
            self.frames.append(surf)

    def hold(self, seconds):
        self.frame(max(1, round(seconds * GIF_FPS)))

    def animate(self, steps=4):
        """Cuadros intermedios de la animación de la última jugada, moviendo
        el reloj de la animación a mano (no depende del tiempo real)."""
        g = self.game
        if not g.anim_move:
            return
        import time
        for k in range(1, steps + 1):
            g.anim_start = time.time() - g.anim_duration * k / steps
            self.frame()
        g.anim_move = None
        g.anim_plan = None

    def click_move(self, uci, think=0.6):
        g = self.game
        move = chess.Move.from_uci(uci)
        g.handle_click(g.center_of_sq(move.from_square))      # selecciona: puntos de jugadas legales
        self.hold(think)
        g.handle_click(g.center_of_sq(move.to_square))
        g.cancel_ai_search()
        self.animate()
        self.hold(0.35)

    def ai_move(self, uci):
        g = self.game
        g.ai_thinking = True
        g.ai_think_start = __import__("time").time() - 1.2
        self.hold(0.5)
        g.ai_thinking = False
        g.execute_move(chess.Move.from_uci(uci))
        g.cancel_ai_search()
        self.animate()
        self.hold(0.35)


def make_gif(frames):
    from PIL import Image
    tmp = Path(tempfile.mkdtemp(prefix="cabrechess-gif-"))
    for i, surf in enumerate(frames):
        pygame.image.save(surf, str(tmp / f"f{i:04d}.png"))
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        vf = (f"scale={GIF_WIDTH}:-1:flags=lanczos,split[a][b];"
              "[a]palettegen=max_colors=96:stats_mode=diff[p];"
              "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle")
        subprocess.run([ffmpeg, "-loglevel", "error", "-y", "-framerate", str(GIF_FPS),
                        "-i", str(tmp / "f%04d.png"), "-vf", vf, "-loop", "0", str(GIF)], check=True)
    else:
        imgs = []
        for p in sorted(tmp.glob("f*.png")):
            im = Image.open(p).convert("RGB")
            h = round(im.height * GIF_WIDTH / im.width)
            imgs.append(im.resize((GIF_WIDTH, h), Image.LANCZOS).quantize(96))
        imgs[0].save(GIF, save_all=True, append_images=imgs[1:], duration=round(1000 / GIF_FPS),
                     loop=0, optimize=True)
    shutil.rmtree(tmp, ignore_errors=True)
    size = GIF.stat().st_size
    print(f"gif {GIF.relative_to(ROOT)}: {len(frames)} cuadros, {size / 1024 / 1024:.2f} MB")
    if size > MAX_GIF_BYTES:
        raise SystemExit(f"el GIF pesa {size} bytes (> 5 MB)")


def record_gif():
    game = cabrechess.CabreChess()
    rec = Recorder(game)
    game.mode = "menu"
    settle(game)
    rec.hold(1.2)
    game.player_color_choice = "white"
    game.ai_level = 3
    game.start_game("vsai")
    game.cancel_ai_search()
    settle(game)
    rec.hold(0.6)
    # Mate pastor: 1.e4 e5 2.Bc4 Nc6 3.Qh5 Nf6?? 4.Qxf7#
    for mine, theirs in (("e2e4", "e7e5"), ("f1c4", "b8c6"), ("d1h5", "g8f6")):
        rec.click_move(mine)
        rec.ai_move(theirs)
    # Flecha "verde" como en Lichess antes de la jugada final
    game.user_shapes.toggle(game.shapes_key(), chess.H5, chess.F7, "green")
    rec.hold(0.8)
    game.user_shapes.toggle(game.shapes_key(), chess.H5, chess.F7, "green")
    rec.click_move("h5f7", think=0.5)
    game.game_over_panel = True
    game.support_prompt = False
    rec.hold(2.5)
    make_gif(rec.frames)


# ── capturas ─────────────────────────────────────────────────────────────────
def screenshots():
    SHOTS.mkdir(parents=True, exist_ok=True)
    game = cabrechess.CabreChess()
    game.mode = "menu"
    save(game, "menu.png")

    # Partida contra la IA (blancas), Italiana
    game.player_color_choice = "white"
    game.start_game("vsai")
    game.cancel_ai_search()
    play(game, ["e2e4", "e7e5", "g1f3", "b8c6", "f1c4", "f8c5", "c2c3", "g8f6", "d2d4"])
    game.user_shapes.toggle(game.shapes_key(), chess.D4, chess.E5, "green")
    save(game, "partida.png")

    # Con negras: el tablero se gira solo
    game.player_color_choice = "black"
    game.start_game("vsai")
    game.cancel_ai_search()
    play(game, ["d2d4", "g8f6", "c2c4", "e7e6", "b1c3", "f8b4"])
    save(game, "vs_ia_negras.png")

    # Tiempo agotado con material insuficiente: tablas
    game.player_color_choice = "white"
    game.start_game("pvp")
    game.time_white = 0.0
    game.time_black = 42.0
    game.board = chess.Board("6k1/5ppp/8/8/8/8/1K6/8 b - - 0 60")
    game.flag_fall(chess.BLACK)
    game.game_over_panel = True
    save(game, "tiempo_agotado.png")

    # Chess960, posición 237
    from cabrechess.chess960 import new_board
    game.start_game("pvp")
    game.board = new_board(237)
    game.move_history_san = []
    play(game, ["h2h3", "d7d6", "f1g3", "c8d7", "g1h2", "e7e5", "e2e4", "d8e7"])
    save(game, "chess960.png")

    # Análisis con mejor jugada y gráfico
    game.start_game("analysis")
    play(game, ["e2e4", "c7c5", "g1f3", "d7d6", "d2d4", "c5d4", "f3d4", "g8f6", "b1c3", "a7a6"])
    game.update()
    game.get_analyzer().wait(game.board, timeout=60)
    game.update()
    save(game, "analisis.png")

    # Puzzle del día (fecha fija)
    game.open_puzzle(daily=True, today=datetime.date(2026, 12, 5))
    save(game, "puzzle_del_dia.png")

    # Estadísticas con algunas partidas
    rng = random.Random(7)
    base = datetime.datetime(2026, 11, 20, 18, 0)
    for i in range(14):
        level = rng.choice([2, 3, 3, 4])
        result = rng.choice(["win", "win", "draw", "loss"])
        stats.record_game(result, level, rng.choice(["white", "black"]), time_control="5+3",
                          termination="checkmate", date=base + datetime.timedelta(hours=7 * i),
                          variant="chess960" if i % 5 == 0 else "standard")
    game.open_stats()
    save(game, "estadisticas.png")


def main():
    screenshots()
    record_gif()


if __name__ == "__main__":
    main()
