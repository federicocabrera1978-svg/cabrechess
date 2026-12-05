"""Las imágenes del README existen y el GIF no es pesado (< 5 MB)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_imagenes_del_readme_existen():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    refs = re.findall(r'src="((?:docs|cabrechess)/[^"]+)"', readme)
    assert "docs/cabrechess.gif" in refs
    faltan = [r for r in refs if not (ROOT / r).is_file()]
    assert faltan == []


def test_gif_liviano_y_animado():
    gif = ROOT / "docs" / "cabrechess.gif"
    data = gif.read_bytes()
    assert data[:6] in (b"GIF87a", b"GIF89a")
    assert len(data) < 5 * 1024 * 1024
    assert data.count(b"\x21\xf9\x04") > 10        # muchos cuadros (Graphic Control Extension)
