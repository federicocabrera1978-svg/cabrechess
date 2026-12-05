#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Sube los builds de un release de GitHub a itch.io con butler.
#
#   ./docs/itchio/butler_upload.sh --user USUARIO_ITCH [--game cabrechess]
#                                  [--tag v1.6.0] [--push]
#
# Por defecto es un ENSAYO (dry run): descarga y verifica los assets y muestra
# los comandos de butler, pero NO sube nada. Para subir de verdad hay que pasar
# --push (y tener butler instalado y logueado: `butler login`).
#
# Requisitos: bash, curl, sha256sum (o shasum), tar, unzip; butler solo con --push.
# Docs de butler: https://itch.io/docs/butler/
set -euo pipefail

REPO="federicocabrera1978-svg/cabrechess"
ITCH_USER=""
GAME="cabrechess"
TAG="v1.6.0"
PUSH=0
WORKDIR=""

usage() { sed -n '4,15p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }

while [ $# -gt 0 ]; do
  case "$1" in
    --user) ITCH_USER="$2"; shift 2 ;;
    --game) GAME="$2"; shift 2 ;;
    --tag) TAG="$2"; shift 2 ;;
    --workdir) WORKDIR="$2"; shift 2 ;;
    --push) PUSH=1; shift ;;
    -h|--help) usage 0 ;;
    *) echo "Opción desconocida: $1" >&2; usage 1 ;;
  esac
done

[ -n "$ITCH_USER" ] || { echo "Falta --user (tu usuario de itch.io)" >&2; exit 1; }
case "$TAG" in v[0-9]*.[0-9]*.[0-9]*) ;; *) echo "--tag tiene que ser vX.Y.Z" >&2; exit 1 ;; esac
VERSION="${TAG#v}"
TARGET="$ITCH_USER/$GAME"
BASE_URL="https://github.com/$REPO/releases/download/$TAG"
WORKDIR="${WORKDIR:-$(mktemp -d -t cabrechess-itch-XXXXXX)}"
mkdir -p "$WORKDIR"

# canal  asset
CHANNELS=(
  "windows CabreChess-win64.zip"
  "windows-onefile CabreChess.exe"
  "linux CabreChess-linux64.tar.gz"
  "mac CabreChess-macos-arm64.dmg"
)

sha_check() {
  if command -v sha256sum >/dev/null; then sha256sum -c "$1"; else shasum -a 256 -c "$1"; fi
}

echo "Release $TAG -> itch.io $TARGET (versión $VERSION)"
echo "Carpeta de trabajo: $WORKDIR"
[ "$PUSH" = 1 ] || echo "*** ENSAYO: no se sube nada (usá --push para subir) ***"

cd "$WORKDIR"
for entry in "${CHANNELS[@]}"; do
  read -r channel asset <<<"$entry"
  echo
  echo "== $asset -> canal $channel"
  [ -f "$asset" ] || curl -fL --retry 3 -o "$asset" "$BASE_URL/$asset"
  curl -fsSL --retry 3 -o "$asset.sha256" "$BASE_URL/$asset.sha256"
  sha_check "$asset.sha256"

  src="$asset"
  case "$asset" in
    *.zip)    rm -rf "dir-$channel"; mkdir "dir-$channel"; unzip -q "$asset" -d "dir-$channel"; src="dir-$channel" ;;
    *.tar.gz) rm -rf "dir-$channel"; mkdir "dir-$channel"; tar -xzf "$asset" -C "dir-$channel"; src="dir-$channel" ;;
  esac

  cmd=(butler push "$src" "$TARGET:$channel" --userversion "$VERSION")
  if [ "$PUSH" = 1 ]; then
    command -v butler >/dev/null || { echo "butler no está instalado" >&2; exit 1; }
    "${cmd[@]}"
  else
    printf 'se ejecutaría:'; printf ' %q' "${cmd[@]}"; echo
  fi
done

echo
if [ "$PUSH" = 1 ]; then
  echo "Listo. Revisá el estado con: butler status $TARGET"
else
  echo "Ensayo terminado. Para subir: $0 --user $ITCH_USER --game $GAME --tag $TAG --push"
fi
