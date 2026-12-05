"""Kit de itch.io (docs/itchio): está completo y el script es un ensayo por defecto."""
import struct
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent / "docs" / "itchio"


def _png_size(path):
    data = path.read_bytes()[:24]
    assert data[:8] == b"\x89PNG\r\n\x1a\n", path
    return struct.unpack(">II", data[16:24])


def test_archivos_del_kit():
    for name in ("README.md", "CHECKLIST.md", "pagina_es.md", "pagina_en.md", "assets.md",
                 "butler_upload.sh", "cover.png"):
        assert (KIT / name).is_file(), name
    shots = sorted((KIT / "screenshots").glob("*.png"))
    assert len(shots) >= 5
    for s in shots:
        assert _png_size(s) == (1100, 780)


def test_portada_630x500():
    assert _png_size(KIT / "cover.png") == (630, 500)


def test_textos_con_kofi_precio_y_tags():
    for name in ("pagina_es.md", "pagina_en.md"):
        text = (KIT / name).read_text(encoding="utf-8")
        assert "ko-fi.com/federicocabrera" in text
        assert "$0 or donate" in text and "USD 3" in text
        assert "`chess`" in text and "Windows, macOS, Linux" in text


def test_checklist_empieza_por_la_cuenta_y_paypal():
    text = (KIT / "CHECKLIST.md").read_text(encoding="utf-8")
    assert text.index("Cuenta de itch.io") < text.index("PayPal") < text.index("Subir los builds")


def test_script_es_ensayo_por_defecto_y_usa_los_canales():
    text = (KIT / "butler_upload.sh").read_text(encoding="utf-8")
    assert text.startswith("#!/usr/bin/env bash")
    assert "PUSH=0" in text and "--push" in text
    for channel in ("windows CabreChess-win64.zip", "windows-onefile CabreChess.exe",
                    "linux CabreChess-linux64.tar.gz", "mac CabreChess-macos-arm64.dmg"):
        assert channel in text
    assert "sha_check" in text and "--userversion" in text
