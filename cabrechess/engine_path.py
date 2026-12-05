# SPDX-License-Identifier: GPL-3.0-or-later
"""Validación de la ruta del motor UCI externo (Stockfish).

Este módulo NO lanza procesos ni importa chess.engine: solo revisa que la ruta
configurada en settings.json (o CABRECHESS_STOCKFISH) sea un archivo
ejecutable de verdad antes de que cabrechess.stockfish lo arranque.

Reglas:
- texto no vacío, sin caracteres de control ni NUL y de hasta
  ``MAX_ENGINE_PATH_LENGTH`` caracteres;
- un nombre sin carpeta (``stockfish``) se busca en el PATH;
- tiene que existir y ser un **archivo regular** (se siguen los symlinks);
- tiene que ser ejecutable; en Windows además tiene que terminar en ``.exe``
  (nada de ``.bat`` / ``.cmd``, que corren a través de ``cmd.exe``).

El proceso se lanza siempre con una lista de argumentos, nunca con un shell.
"""
import os
import sys
from pathlib import Path

MAX_ENGINE_PATH_LENGTH = 4096


class EnginePathError(OSError):
    """Ruta de motor inválida. Hereda de OSError para que los manejadores que
    ya caen al motor propio ante un OSError la atrapen igual."""


def _which(name, platform):
    """Busca `name` en el PATH (como shutil.which, sin importar shutil)."""
    names = [name]
    if platform.startswith("win") and not name.lower().endswith(".exe"):
        names.insert(0, name + ".exe")
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        if not folder:
            continue
        for n in names:
            cand = os.path.join(folder, n)
            if os.path.isfile(cand):
                return cand
    return None


def _check_text(value, what="La ruta de Stockfish"):
    if not isinstance(value, str):
        raise EnginePathError(f"{what} tiene que ser texto")
    if not value.strip():
        raise EnginePathError(f"{what} está vacía")
    if len(value) > MAX_ENGINE_PATH_LENGTH:
        raise EnginePathError(f"{what} es demasiado larga")
    if any(ord(c) < 32 or ord(c) == 127 for c in value):
        raise EnginePathError(f"{what} tiene caracteres no válidos")


def validate_engine_path(path, *, platform=None):
    """Devuelve la ruta absoluta (str) del ejecutable o lanza EnginePathError."""
    platform = platform or sys.platform
    _check_text(path)
    raw = os.path.expanduser(path.strip())
    if os.sep not in raw and (os.altsep or "/") not in raw:
        found = _which(raw, platform)
        if found:
            raw = found
    p = Path(raw)
    try:
        resolved = p.resolve(strict=True)
    except (OSError, RuntimeError):
        raise EnginePathError(f"No existe el motor: {path}") from None
    if not resolved.is_file():
        raise EnginePathError(f"La ruta de Stockfish no es un archivo: {path}")
    if platform.startswith("win"):
        if resolved.suffix.lower() != ".exe":
            raise EnginePathError("En Windows la ruta de Stockfish tiene que ser un .exe")
    elif not os.access(resolved, os.X_OK):
        raise EnginePathError(f"El motor no tiene permiso de ejecución: {path}")
    # Se lanza la ruta absoluta SIN resolver los symlinks: un venv de Python o
    # un /usr/bin/stockfish -> /opt/... dependen del nombre con el que se llaman.
    return os.path.abspath(raw)


def engine_command(path, *, platform=None):
    """Lista de argumentos para lanzar el motor (sin shell).

    `path` puede ser un texto (lo normal, viene de settings.json) o una lista
    ``[ejecutable, arg1, ...]`` (la usan los tests con un motor UCI falso);
    en ese caso se valida el ejecutable y que los argumentos sean texto."""
    if isinstance(path, (list, tuple)):
        if not path:
            raise EnginePathError("La ruta de Stockfish está vacía")
        exe = validate_engine_path(path[0], platform=platform)
        args = list(path[1:])
        for a in args:
            _check_text(a, "Un argumento del motor")
        return [exe, *args]
    return [validate_engine_path(path, platform=platform)]
