"""Los workflows de GitHub Actions usan actions fijadas a un commit SHA.

Cada `uses:` debe apuntar a un SHA completo (40 hex) con la versión en un
comentario (`# vX.Y.Z`), que es el formato que Dependabot sabe actualizar.
Las líneas comentadas (p. ej. el bloque de SignPath) no se revisan.
"""
import re
from pathlib import Path

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github" / "workflows"
USES = re.compile(r"^\s*(?:-\s+)?uses:\s*(\S+)(.*)$")
PINNED = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")
VERSION_COMMENT = re.compile(r"^\s+#\s*v\d+(\.\d+){0,2}\s*$")


def _uses_lines():
    found = []
    for wf in sorted(WORKFLOWS.glob("*.yml")):
        for n, line in enumerate(wf.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("#"):
                continue
            m = USES.match(line)
            if m:
                found.append((f"{wf.name}:{n}", m.group(1), m.group(2)))
    return found


def test_hay_workflows_con_actions():
    assert len(_uses_lines()) >= 10


def test_todas_las_actions_fijadas_a_sha_con_version():
    malos = [(where, ref, rest) for where, ref, rest in _uses_lines()
             if not PINNED.match(ref) or not VERSION_COMMENT.match(rest)]
    assert malos == [], f"actions sin fijar a SHA o sin '# vX.Y.Z': {malos}"


def test_release_atestigua_los_cuatro_assets():
    text = (WORKFLOWS / "release.yml").read_text(encoding="utf-8")
    assert "actions/attest-build-provenance@" in text
    for asset in ("CabreChess-win64.zip", "CabreChess.exe",
                  "CabreChess-linux64.tar.gz", "CabreChess-macos-arm64.dmg"):
        assert f"dist/{asset}\n" in text
    assert "id-token: write" in text and "attestations: write" in text


def test_permisos_por_defecto_de_solo_lectura():
    for name in ("ci.yml", "release.yml"):
        text = (WORKFLOWS / name).read_text(encoding="utf-8")
        assert re.search(r"(?m)^permissions:\n  contents: read$", text), name
