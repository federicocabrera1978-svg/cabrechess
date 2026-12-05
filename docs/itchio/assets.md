# Qué subir a itch.io

Desde el release **v1.6.0** (o el siguiente, si sale antes de publicar la
página): <https://github.com/federicocabrera1978-svg/cabrechess/releases>.

| Asset del release | Canal de butler | Plataforma en itch.io | Qué se sube |
| ----------------- | --------------- | --------------------- | ----------- |
| `CabreChess-win64.zip` | `windows` | Windows | La carpeta `CabreChess/` descomprimida (butler la sube como directorio; itch app la instala sin extraer a `%TEMP%`). **Recomendado.** |
| `CabreChess.exe` | `windows-onefile` | Windows | El `.exe` de un solo archivo (opcional; algunos antivirus desconfían más de este). |
| `CabreChess-linux64.tar.gz` | `linux` | Linux | La carpeta descomprimida (butler no sube `.tar.gz` tal cual; conserva el bit de ejecución). |
| `CabreChess-macos-arm64.dmg` | `mac` | macOS | El `.dmg` como archivo único (Apple Silicon). |

**No se suben**: los `.sha256` (se verifican antes de subir; el script lo hace)
ni el código fuente (está en GitHub y se enlaza desde la página).

Nombres de los uploads (en *Edit game → Uploads*, después del primer push):

- `windows` → «CabreChess for Windows (recommended)»
- `windows-onefile` → «CabreChess for Windows — single .exe»
- `linux` → «CabreChess for Linux (x86-64)»
- `mac` → «CabreChess for macOS (Apple Silicon)»

butler detecta la plataforma por el nombre del canal (`windows`, `linux`,
`mac`), así que los íconos de plataforma salen solos. La versión de cada
upload es la del release (`--userversion 1.6.0`).

Imágenes de la página: `cover.png` (portada 630x500) y las de `screenshots/`.
Cuando se mergee el PR del GIF del README, también se puede subir
`docs/cabrechess.gif` como primera captura (itch.io acepta GIF).
