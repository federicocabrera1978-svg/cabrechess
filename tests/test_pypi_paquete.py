"""Paquete para PyPI (D6): metadata, assets como package data y workflow manual.

Los tests de metadata y de package data son instantáneos. El que arma el wheel
de verdad se saltea si no están `build` y setuptools>=77 (CI lo cubre en el job
`package` con `python -m build` + `twine check`).
"""

import importlib.util
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "cabrechess"
ASSETS = PKG / "assets"
tomllib = pytest.importorskip("tomllib")  # Python 3.11+ (CI usa 3.12)


def _pyproject():
    return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def _asset_files():
    return {p.relative_to(PKG).as_posix() for p in ASSETS.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


def test_metadata_para_pypi():
    project = _pyproject()["project"]
    assert project["name"] == "cabrechess"
    assert project["license"] == "GPL-3.0-or-later"  # SPDX (PEP 639)
    assert "LICENSE" in project["license-files"]
    assert project["scripts"] == {"cabrechess": "cabrechess:main"}
    assert {d.split(">")[0] for d in project["dependencies"]} == {"pygame", "chess"}
    assert project["requires-python"] == ">=3.9"
    # PEP 639: con license SPDX no van classifiers de licencia.
    assert not any(c.startswith("License ::") for c in project["classifiers"])
    assert "Topic :: Games/Entertainment :: Board Games" in project["classifiers"]
    for key in ("Homepage", "Repository", "Issues", "Changelog"):
        assert project["urls"][key].startswith("https://")


def test_descripcion_pypi_existe_y_usa_links_absolutos():
    readme = _pyproject()["project"]["readme"]
    assert readme["content-type"] == "text/markdown"
    text = (ROOT / readme["file"]).read_text(encoding="utf-8")
    assert "pip install cabrechess" in text
    links = re.findall(r'(?:src|href)="([^"]+)"', text) + re.findall(r"\]\(([^)]+)\)", text)
    assert links
    relativos = [u for u in links if not u.startswith("https://")]
    assert relativos == [], f"PyPI no resuelve links relativos: {relativos}"


def test_package_data_incluye_todos_los_assets():
    patterns = _pyproject()["tool"]["setuptools"]["package-data"]["cabrechess"]
    cubiertos = {p.relative_to(PKG).as_posix() for pat in patterns for p in PKG.glob(pat) if p.is_file()}
    faltan = sorted(_asset_files() - cubiertos)
    assert faltan == [], f"assets que no entrarían al wheel: {faltan}"


def test_assets_se_resuelven_relativos_al_paquete():
    from cabrechess import puzzles, sprites

    assert sprites.ASSETS_DIR == ASSETS
    assert (sprites.ASSETS_DIR / "pieces" / "cburnett" / "wK.png").is_file()
    assert (sprites.ASSETS_DIR / "logo" / "cabrechess_64.png").is_file()
    assert puzzles.PUZZLES_CSV.is_file()
    assert puzzles.PUZZLES_CSV.parent.parent == ASSETS


def _puede_armar_wheel():
    if importlib.util.find_spec("build") is None:
        return False
    try:
        import setuptools
    except ImportError:
        return False
    return int(setuptools.__version__.split(".")[0]) >= 77


@pytest.mark.skipif(not _puede_armar_wheel(), reason="requiere 'build' y setuptools>=77")
def test_wheel_trae_assets_y_entry_point(tmp_path):
    src = tmp_path / "src"
    src.mkdir()
    for name in ("pyproject.toml", "LICENSE"):
        shutil.copy2(ROOT / name, src / name)
    shutil.copytree(ROOT / "docs" / "pypi", src / "docs" / "pypi")
    shutil.copytree(PKG, src / "cabrechess", ignore=shutil.ignore_patterns("__pycache__"))
    out = tmp_path / "dist"
    subprocess.run(
        [sys.executable, "-m", "build", "--wheel", "--no-isolation", "--outdir", str(out), str(src)],
        check=True,
        capture_output=True,
    )
    (wheel,) = out.glob("cabrechess-*-py3-none-any.whl")
    with zipfile.ZipFile(wheel) as zf:
        names = set(zf.namelist())
        dist_info = next(n.split("/")[0] for n in names if n.endswith(".dist-info/METADATA"))
        entry_points = zf.read(f"{dist_info}/entry_points.txt").decode()
        metadata = zf.read(f"{dist_info}/METADATA").decode()
    faltan = sorted(f"cabrechess/{a}" for a in _asset_files() if f"cabrechess/{a}" not in names)
    assert faltan == []
    assert "cabrechess/__init__.py" in names
    assert not any("__pycache__" in n or n.startswith("tests/") for n in names)
    assert "cabrechess = cabrechess:main" in entry_points
    assert "License-Expression: GPL-3.0-or-later" in metadata


def test_workflow_pypi_solo_manual_con_trusted_publishing():
    text = (ROOT / ".github" / "workflows" / "pypi.yml").read_text(encoding="utf-8")
    on_block = re.search(r"(?ms)^on:\n(.*?)^\S", text).group(1)
    assert "workflow_dispatch:" in on_block
    for trigger in ("push", "pull_request", "release", "schedule", "tags"):
        assert not re.search(rf"(?m)^  {trigger}\b", on_block), trigger
    assert re.search(r"(?m)^permissions:\n  contents: read$", text)
    assert "pypa/gh-action-pypi-publish@" in text
    assert "id-token: write" in text
    assert "name: pypi\n" in text and "name: testpypi\n" in text
    assert "repository-url: https://test.pypi.org/legacy/" in text
    assert "twine check --strict dist/*" in text
    # Sin tokens: Trusted Publishing (OIDC).
    assert "password:" not in text and "secrets." not in text


def test_docs_explican_trusted_publisher():
    text = (ROOT / "docs" / "pypi" / "PUBLICAR.md").read_text(encoding="utf-8")
    for needle in ("federicocabrera1978-svg", "cabrechess", "pypi.yml", "pypi", "testpypi", "Trusted Publisher"):
        assert needle in text
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "pip install cabrechess" in readme
