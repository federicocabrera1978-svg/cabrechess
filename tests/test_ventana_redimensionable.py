"""Ventana redimensionable con escalado y soporte HiDPI (A9)."""
import json

import chess
import pygame
import pytest

from cabrechess import display, settings
from cabrechess.constants import BOARD_X, BOARD_Y, SQUARE_SIZE, WINDOW_H, WINDOW_W


def _cfg():
    return json.loads(settings.settings_path().read_text(encoding="utf-8"))


# ─── Viewport y conversión de coordenadas ────────────────────────────────────
def test_viewport_tamano_logico_es_identidad():
    assert display.compute_viewport(WINDOW_W, WINDOW_H) == (1.0, 0, 0, WINDOW_W, WINDOW_H)


@pytest.mark.parametrize("win", [(1650, 1170), (2200, 1560), (900, 600), (1920, 1080),
                                 (800, 1200), (3840, 2160)])
@pytest.mark.parametrize("mode", display.SCALE_MODES)
def test_viewport_mantiene_proporcion_y_entra(win, mode):
    scale, x, y, w, h = display.compute_viewport(*win, mode=mode)
    assert 0 <= x and 0 <= y and x + w <= win[0] and y + h <= win[1]
    assert abs(w / h - WINDOW_W / WINDOW_H) < 0.01
    # letterbox centrado
    assert abs((win[0] - w) - 2 * x) <= 1 and abs((win[1] - h) - 2 * y) <= 1


def test_viewport_ocupa_el_lado_limitante():
    _s, x, y, w, h = display.compute_viewport(1920, 1080)
    assert h == 1080 and y == 0 and x > 0            # barras a los costados
    _s, x, y, w, h = display.compute_viewport(1100, 1200)
    assert w == 1100 and x == 0 and y > 0            # barras arriba y abajo


def test_viewport_casi_uno_a_uno_queda_exacto():
    scale, x, y, w, h = display.compute_viewport(WINDOW_W + 40, WINDOW_H + 30)
    assert scale == 1.0 and (w, h) == (WINDOW_W, WINDOW_H) and (x, y) == (20, 15)


def test_modo_nitido_usa_escalas_enteras():
    scale, *_ = display.compute_viewport(3840, 2160, mode="nitido")    # 4K
    assert scale == 2.0
    _s, x, y, w, h = display.compute_viewport(3840, 2160, mode="nitido")
    assert (w, h) == (2 * WINDOW_W, 2 * WINDOW_H)
    assert display.compute_viewport(3840, 2160, mode="suave")[0] > 2.5
    # más chica que el juego: no hay escala entera posible, se reduce suave
    scale, *_ = display.compute_viewport(900, 600, mode="nitido")
    assert 0.7 < scale < 1


@pytest.mark.parametrize("win", [(1650, 1170), (900, 640), (1920, 1080), (3840, 2160)])
def test_ida_y_vuelta_de_coordenadas(win):
    vp = display.compute_viewport(*win)
    scale, x0, y0, w, h = vp
    for lx, ly in [(0, 0), (BOARD_X + 5, BOARD_Y + 5), (550, 390), (WINDOW_W - 1, WINDOW_H - 1)]:
        wx = x0 + int((lx + 0.5) * scale)
        wy = y0 + int((ly + 0.5) * scale)
        bx, by = display.window_to_logical((wx, wy), vp)
        assert abs(bx - lx) <= 1 and abs(by - ly) <= 1


def test_click_en_las_barras_negras_no_toca_nada():
    vp = display.compute_viewport(1920, 1080)
    assert display.window_to_logical((5, 500), vp) == (-1, -1)
    assert display.window_to_logical((1915, 500), vp) == (-1, -1)


def test_scale_frame_elige_el_metodo():
    pygame.init()
    surf = pygame.Surface((10, 8))
    surf.fill((0, 0, 0))
    surf.set_at((0, 0), (255, 255, 255))
    assert display.scale_frame(surf, (10, 8), 1.0) is surf
    big = display.scale_frame(surf, (20, 16), 2.0)        # entero: vecino más cercano
    assert big.get_at((1, 1))[:3] == (255, 255, 255)
    assert big.get_at((2, 2))[:3] == (0, 0, 0)
    assert display.scale_frame(surf, (15, 12), 1.5).get_size() == (15, 12)


# ─── Tamaño mínimo y persistencia ────────────────────────────────────────────
def test_tamano_minimo_y_restaurar():
    assert display.clamp_window_size(100, 100) == (display.MIN_W, display.MIN_H)
    desk = (1920, 1080)
    assert display.restore_window_size([1300, 900], desk) == (1300, 900)
    assert display.restore_window_size([5000, 4000], desk) == desk      # no más que el escritorio
    assert display.restore_window_size([200, 100], desk) == (display.MIN_W, display.MIN_H)
    assert display.restore_window_size(None, desk) == display.initial_window_size(desk)
    assert display.restore_window_size("grande", desk) == display.initial_window_size(desk)


@pytest.mark.parametrize("valor", [None, "1200x800", [1200], [1200, "a"], [True, 800],
                                   [-5, 800], [0, 0], [99999, 800], {"w": 1}])
def test_window_size_invalido_se_ignora(tmp_path, valor):
    p = tmp_path / "settings.json"
    p.write_text(json.dumps({"window_size": valor}))
    assert settings.load_settings(p)["window_size"] is None


def test_settings_de_ventana_se_sanean(tmp_path):
    p = tmp_path / "settings.json"
    p.write_text(json.dumps({"window_size": [1300.0, 900], "window_maximized": "si",
                             "scale_mode": "pixelado"}))
    cfg = settings.load_settings(p)
    assert cfg["window_size"] == [1300, 900]
    assert cfg["window_maximized"] is False
    assert cfg["scale_mode"] == "suave"
    p.write_text(json.dumps({"window_maximized": True, "scale_mode": "nitido"}))
    cfg = settings.load_settings(p)
    assert cfg["window_maximized"] is True and cfg["scale_mode"] == "nitido"


def test_redimensionar_guarda_el_tamano_al_soltar(game):
    game.on_resize(1400, 1000)
    assert game.windowed_size == (1400, 1000)
    t = game._window_dirty_at
    assert not game.save_window_settings(now=t + 0.1)        # todavía arrastrando
    assert game.save_window_settings(now=t + 1)
    cfg = _cfg()
    assert cfg["window_size"] == [1400, 1000] and cfg["window_maximized"] is False
    # sin cambios no vuelve a escribir
    game.on_resize(1400, 1000)
    assert not game.save_window_settings(force=True)


def test_resize_por_debajo_del_minimo_se_acota(game):
    pygame.display.set_mode((300, 200), pygame.RESIZABLE)
    game.on_resize(300, 200)
    assert game.windowed_size == (display.MIN_W, display.MIN_H)
    assert pygame.display.get_surface().get_size() == (display.MIN_W, display.MIN_H)


def test_maximizada_no_pisa_el_tamano_normal(game):
    game.on_resize(1200, 850)
    game.on_maximize(True)
    game.on_resize(1920, 1050)          # tamaño de la ventana maximizada
    assert game.save_window_settings(force=True)
    cfg = _cfg()
    assert cfg["window_size"] == [1200, 850] and cfg["window_maximized"] is True
    game.on_maximize(False)
    game.save_window_settings(force=True)
    assert _cfg()["window_maximized"] is False


def test_al_abrir_usa_el_tamano_guardado(game):
    settings.save_setting("window_size", [900, 700])
    settings.save_setting("window_maximized", False)
    import cabrechess
    g2 = cabrechess.CabreChess()
    assert g2.windowed_size == (900, 700)
    assert pygame.display.get_surface().get_size() == (900, 700)


def test_eventos_de_ventana(game):
    pygame.display.set_mode((1500, 1000), pygame.RESIZABLE)
    pygame.event.clear()
    pygame.event.post(pygame.event.Event(pygame.VIDEORESIZE, w=1500, h=1000, size=(1500, 1000)))
    pygame.event.post(pygame.event.Event(pygame.WINDOWMAXIMIZED))
    assert game.handle_events() is not False
    assert game.maximized
    pygame.event.post(pygame.event.Event(pygame.WINDOWRESTORED))
    game.handle_events()
    assert not game.maximized


# ─── Mouse en ventana escalada ───────────────────────────────────────────────
def _window_pos(game, sq):
    """Centro de la casilla `sq` en coordenadas de la ventana real."""
    scale, x0, y0, _w, _h = game.viewport()
    lx, ly = game.sq_to_pixel(sq)
    return (x0 + int((lx + SQUARE_SIZE / 2) * scale), y0 + int((ly + SQUARE_SIZE / 2) * scale))


@pytest.mark.parametrize("win", [(1650, 1170), (1920, 1080), (880, 620)])
def test_jugar_con_clicks_en_ventana_escalada(game, win):
    pygame.display.set_mode(win, pygame.RESIZABLE)
    game.on_resize(*win)
    game.start_game("pvp")
    for sq in (chess.E2, chess.E4):
        pos = _window_pos(game, sq)
        pygame.event.clear()
        pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=pos))
        pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONUP, button=1, pos=pos))
        game.handle_events()
    assert game.board.move_stack and game.board.peek() == chess.Move.from_uci("e2e4")


def test_flecha_con_click_derecho_en_ventana_escalada(game):
    pygame.display.set_mode((1920, 1080), pygame.RESIZABLE)
    game.start_game("pvp")
    a, b = _window_pos(game, chess.G1), _window_pos(game, chess.F3)
    pygame.event.clear()
    pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=3, pos=a))
    pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONUP, button=3, pos=b))
    game.handle_events()
    shapes = game.current_shapes()
    assert [(s.orig, s.dest) for s in shapes] == [(chess.G1, chess.F3)]


def test_ajuste_de_escalado_se_elige_y_guarda(game):
    game.mode = "settings"
    for label, _y, _a, options, _setter in game.settings_rows():
        if label == "Escalado":
            rect = next(o[1] for o in options if o[3] == "nitido")
            game.handle_click(rect.center)
            break
    else:
        raise AssertionError("falta la fila Escalado")
    assert game.scale_mode == "nitido" and _cfg()["scale_mode"] == "nitido"
    pygame.display.set_mode((2300, 1600), pygame.RESIZABLE)
    assert game.viewport()[0] == 2.0
    game.draw()     # present() con escala entera no falla
