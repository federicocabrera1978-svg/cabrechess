"""Internacionalización (C7 parte 1): diccionario de textos español/inglés."""
import json

import pygame
import pytest

from cabrechess import i18n, settings


@pytest.fixture(autouse=True)
def _idioma_limpio():
    """Cada test arranca y termina en español (sin dejar "en" en settings.json)."""
    i18n.set_language("es")
    yield
    i18n.set_language("es")
    settings.save_setting("language", "es")


def _cfg():
    return json.loads(settings.settings_path().read_text(encoding="utf-8"))


def _click_option(game, label, value):
    for lbl, _y, _acc, options, _setter in game.settings_rows():
        if lbl == label:
            for _t, rect, _sel, v in options:
                if v == value:
                    game.handle_click(rect.center)
                    return
    raise AssertionError(f"no está la opción {label}={value}")


def test_idiomas_soportados():
    assert i18n.SUPPORTED_LANGUAGES == ["es", "en"]
    assert i18n.DEFAULT_LANGUAGE == "es"
    assert set(i18n.LANGUAGE_NAMES) == set(i18n.SUPPORTED_LANGUAGES)


def test_cada_clave_tiene_los_dos_idiomas():
    for key, entry in i18n.TEXTS.items():
        for lang in i18n.SUPPORTED_LANGUAGES:
            assert isinstance(entry.get(lang), str) and entry[lang].strip(), (key, lang)


def test_set_y_get_language():
    assert i18n.set_language("en") == "en" and i18n.get_language() == "en"
    assert i18n.t("menu.play_ai") == "Play vs AI"
    assert i18n.set_language("fr") == "es"          # no soportado: español
    assert i18n.set_language(None) == "es"
    assert i18n.set_language("EN") == "en"
    assert i18n.t("menu.play_ai") == "Play vs AI"


def test_fallback_a_espanol_y_a_la_clave(monkeypatch):
    monkeypatch.setitem(i18n.TEXTS, "prueba.solo_es", {"es": "Solo español"})
    i18n.set_language("en")
    assert i18n.t("prueba.solo_es") == "Solo español"
    assert i18n.t("no.existe") == "no.existe"
    assert i18n.t("menu.play_ai", lang="es") == "Jugar contra IA"


def test_formato():
    assert i18n.t("settings.every", n=5) == "Cada 5"
    assert i18n.t("settings.every", lang="en", n=10) == "Every 10"
    assert i18n.t("settings.every") == "Cada {n}"         # sin argumentos, tal cual
    assert i18n.t("settings.every", otro=1) == "Cada {n}"  # falta n: no rompe


def test_language_en_settings_ida_y_vuelta(tmp_path):
    p = tmp_path / "settings.json"
    assert settings.load_settings(p)["language"] == "es"
    assert settings.save_setting("language", "en", p)
    assert settings.load_settings(p)["language"] == "en"
    p.write_text(json.dumps({"language": "klingon", "sound": False}))
    cfg = settings.load_settings(p)
    assert cfg["language"] == "es" and cfg["sound"] is False


def test_fila_idioma_en_ajustes_cambia_y_guarda(game):
    game.mode = "settings"
    labels = [r[0] for r in game.settings_rows()]
    assert "Idioma" in labels
    _click_option(game, "Idioma", "en")
    assert i18n.get_language() == "en" and _cfg()["language"] == "en"
    labels = [r[0] for r in game.settings_rows()]
    assert labels[:6] == ["Board", "Sound", "Color vs AI", "Ko-fi reminder", "Scaling", "Language"]
    assert game.settings_back_button()[0] == "Back to menu"
    game.draw_settings()
    _click_option(game, "Language", "es")
    assert i18n.get_language() == "es" and _cfg()["language"] == "es"
    assert game.settings_back_button()[0] == "Volver al menú"


def test_menu_en_ingles(game):
    game.mode = "menu"
    es = [b[0] for b in game.menu_main_buttons()]
    assert es[0] == "Jugar contra IA"
    game.set_language("en")
    assert [b[0] for b in game.menu_main_buttons()] == [
        "Play vs AI", "2 Players (PvP)", "Analysis", "Saved games"]
    assert [b[0] for b in game.menu_load_buttons()] == ["Load PGN", "Load FEN"]
    assert [r[0] for r in game.menu_option_rows()][:4] == ["AI level:", "Color (vs AI):",
                                                           "Time:", "Variant:"]
    color_row = game.menu_option_rows()[1][3]
    assert [o[0] for o in color_row] == ["White", "Black", "Random"]
    assert game.menu_settings_button()[0] == "Settings"
    assert game.menu_support_button()[0] == "Support on Ko-fi"
    assert game.menu_puzzle_button()[0] == "Daily puzzle"
    assert game.menu_stats_button()[0] == "Statistics"
    game.draw()     # se dibuja sin errores


def test_idioma_guardado_se_usa_al_abrir():
    settings.save_setting("language", "en")
    import cabrechess
    g = cabrechess.CabreChess()
    assert i18n.get_language() == "en"
    assert g.menu_main_buttons()[0][0] == "Play vs AI"
    assert pygame.display.get_caption()[0] == "CabreChess"
