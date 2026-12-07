<p align="center">
  <img src="cabrechess/assets/logo/banner.png" alt="CabreChess" width="520">
</p>

<p align="center">
  <a href="https://github.com/federicocabrera1978-svg/cabrechess/actions/workflows/ci.yml"><img src="https://github.com/federicocabrera1978-svg/cabrechess/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencia-GPL--3.0--or--later-blue.svg" alt="Licencia GPL-3.0-or-later"></a>
  <img src="https://img.shields.io/badge/python-3.9%2B-blue.svg" alt="Python 3.9+">
  <a href="https://ko-fi.com/federicocabrera"><img src="https://img.shields.io/badge/Ko--fi-apoyar-FF5E5B?logo=ko-fi&logoColor=white" alt="Apoyar en Ko-fi"></a>
</p>

# CabreChess

Ajedrez de escritorio hecho con `pygame` y `python-chess`, inspirado en Lichess.
Por Federico Cabrera.

*[English version below](#english)*

<p align="center">
  <img src="docs/cabrechess.gif" alt="Partida contra la IA: clic, jugadas legales, animación y jaque mate" width="720">
</p>

<p align="center">
  <img src="docs/screenshots/menu.png" alt="Menú principal" width="48%">
  <img src="docs/screenshots/partida.png" alt="Partida en curso" width="48%">
</p>
<p align="center">
  <img src="docs/screenshots/vs_ia_negras.png" alt="Jugando con negras contra la IA" width="48%">
  <img src="docs/screenshots/tiempo_agotado.png" alt="Tiempo agotado: tablas por material insuficiente" width="48%">
</p>
<p align="center">
  <img src="docs/screenshots/chess960.png" alt="Partida Chess960 (posición 237): el rey negro marca el enroque largo" width="48%">
  <img src="docs/screenshots/estadisticas.png" alt="Estadísticas locales contra la IA" width="48%">
</p>
<p align="center">
  <img src="docs/screenshots/analisis.png" alt="Modo análisis: mejor jugada, barra y gráfico de evaluación" width="48%">
  <img src="docs/screenshots/puzzle_del_dia.png" alt="Puzzle del día de la base de Lichess" width="48%">
</p>

<sub>El GIF y las capturas se generan sin pantalla con `python tools/capturas_readme.py`.</sub>

## Funcionalidades

- **Contra la IA** con seis niveles (1 Principiante, 2 Novato, 3 Aficionado, 4 Club,
  5 Fuerte y 6 Experto). El motor es propio: alfa-beta con profundización iterativa,
  búsqueda de quietud, orden de jugadas MVV-LVA y tablas de posición para todas las
  piezas, con un tope de tiempo por jugada (de 0,3 s en el nivel 1 a 4 s en el 6) que
  además se ajusta a su reloj. Corre en un hilo aparte para que la interfaz no se trabe.
- **Elegís el color** contra la IA: blancas, negras o al azar (con negras el tablero se gira solo).
- **2 jugadores** en la misma compu (PvP).
- **Modo análisis** con barra y gráfico de evaluación.
- **Reloj** con controles estilo Lichess (1+0, 2+1, 3+2, 5+3, 10+5 y 15+10) que se recuerdan. Si se te cae la bandera
  y al rival no le alcanza el material para ganar, son tablas (como en el reglamento).
- **Abandonar y ofrecer tablas** (botones de la bandera y ½ del panel). Contra la IA, acepta
  tablas solo si va perdiendo o si la posición está pareja desde la jugada 30;
  en 2 jugadores responde el rival.
- **Deshacer** completo: devuelve también los relojes, las piezas capturadas y la evaluación.
- **Premoves**, arrastrar y soltar, resaltado de jugadas legales y de la última jugada,
  promoción con selector.
- **Nombre de la apertura** con su código ECO arriba de la lista de jugadas (reconoce
  transposiciones) y en los headers `ECO`/`Opening` del PGN.
- **Exportar a PGN** (se abre en Lichess, ChessBase, etc.) y **cargar PGN o FEN**
  desde el menú (botones *Cargar PGN* / *Cargar FEN*), para revisar en análisis.
- **Puzzle del día**: una táctica diaria de la base pública de Lichess (CC0), con
  rating y temas, pista, solución, "Otro puzzle" y racha de días seguidos.
- **Estadísticas locales** (botón arriba a la izquierda del menú): partidas jugadas
  contra la IA, victorias, empates y derrotas por nivel, últimas partidas y un
  **Elo estimado** (fórmula Elo estándar, K = 32, empezando en 1200). Se guardan
  solas en `stats.json`, en la misma carpeta que `settings.json`, y se pueden
  reiniciar (pide confirmación).
- **Chess960 (Fischer Random)**: en la fila **Variante** del menú elegís *Clásico* o
  *Chess960* para *Jugar contra IA*, *2 Jugadores* y *Análisis*. Al lado aparece el
  selector de posición: **Azar** (una distinta en cada partida), **−** / **+** para
  recorrerlas, o clic en el **número** para escribir una de 0 a 959 (la 518 es la
  clásica); se recuerda en `settings.json`. El número de posición se ve arriba de la
  lista de jugadas. Para **enrocar** llevá el rey sobre su torre
  (clic o arrastre) o a su casilla final (g1/c1) si esa casilla no es una jugada normal
  del rey; se animan las dos piezas. El PGN sale con `Variant "Chess960"`, `SetUp` y
  `FEN` (en ese orden, como Lichess) y se vuelve a cargar con *Cargar PGN*, incluso si
  viene de otro programa sin el header `Variant` (también un FEN 960 con *Cargar FEN*).
  La IA propia y Stockfish (con `UCI_Chess960`) juegan 960; las partidas cuentan en las
  estadísticas como las demás y se ven aparte en la fila "Chess960".
- **Español o inglés**: en *Ajustes → Idioma* elegís *Español* o *English*; cambia al
  instante toda la interfaz (menú, partida, análisis, puzzles, estadísticas, diálogos y
  nombres de aperturas) y se recuerda en `settings.json`.
- Piezas **cburnett** (las de Lichess) y ejecutables para Windows, Linux y macOS con checksum SHA-256.

## Partidas guardadas y análisis

- **Cada partida terminada se guarda sola** (2 jugadores y vs IA) en una base local
  SQLite: `%APPDATA%\CabreChess\partidas.db` en Windows, `~/.cabrechess/partidas.db`
  en Linux/macOS. Guarda PGN, fecha, jugadores, modo, resultado, motivo, apertura (ECO)
  y control de tiempo. "Guardar PGN" sigue disponible para exportar a mano.
- **Menú → Partidas guardadas**: lista (fecha, modo, resultado, apertura), abrir en
  análisis (doble click o Enter), exportar PGN y borrar (pide confirmación).
- **Análisis**: en el modo Análisis y al revisar una partida terminada se muestran la
  **mejor jugada** (flecha verde + SAN) y la evaluación. Por defecto lo calcula el motor
  propio en un hilo del mismo proceso: no lanza programas externos.
- **Errores marcados al terminar**: cuando termina la partida (o abrís una terminada)
  se analizan todas las jugadas en segundo plano y se marcan en la lista las
  imprecisiones (**?!**), los errores (**?**) y los errores graves (**??**), con el
  mismo criterio que Lichess (cuánto bajan las chances de ganar). Abajo se ve el
  conteo por bando, y el PGN exportado los incluye como `$6`, `$2` y `$4`.
- **Stockfish (opcional, apagado por defecto)**: creá `settings.json` en la misma
  carpeta de datos con `{"stockfish_path": "C:/ruta/stockfish.exe"}` (o definí la
  variable `CABRECHESS_STOCKFISH`). Si la ruta no anda, vuelve solo al motor propio.
  Con la ruta configurada, el menú suma **Rival IA: CabreChess / Stockfish** para jugar
  contra Stockfish; los niveles 1 a 6 usan su `Skill Level` (0 a 20).
  `analysis_depth` (1-5, por defecto 3) ajusta la profundidad del motor propio.
  `board_theme` (`marron`, `azul`, `verde` o `gris`) elige el tablero; también se cambia con `T`.
  `support_prompt_every` (por defecto 5, `0` = nunca) fija cada cuántas partidas aparece
  el aviso para apoyar en Ko-fi; el botón **Apoyar en Ko-fi** del menú está siempre.

## Controles

| Acción | Cómo |
|---|---|
| Mover | Click en origen y destino, o arrastrar y soltar |
| Premove | Mover una pieza propia mientras le toca al rival |
| Cancelar premove | Click derecho o `Esc` |
| Flechas y círculos (como Lichess) | Click derecho en una casilla = círculo; arrastrar con click derecho = flecha. Verde; `Shift`/`Ctrl` rojo, `Alt` azul, `Shift+Alt` amarillo. Repetir la forma la borra; click izquierdo en el tablero o mover borra todo |
| Deshacer | `Ctrl+Z` o el botón ← |
| Abandonar | Botón de la bandera (pide confirmación) |
| Ofrecer tablas | Botón ½ (una oferta por jugada; `Esc` cierra el diálogo) |
| Girar el tablero | `F` |
| Activar / silenciar el sonido | `M` (se recuerda para la próxima vez) |
| Cambiar el tema del tablero (Marrón, Azul, Verde, Gris) | `T` (se recuerda para la próxima vez) |
| Reiniciar la partida | `R` |
| Volver al menú / salir | `Esc` |
| Guardar PGN | Botón del disquete o "Guardar PGN" al terminar (sin diálogo disponible, se guarda en `~/Documents/CabreChess/`) |
| Cargar PGN / FEN | Botones del menú; el PGN abre un archivo y el FEN pide pegar la posición |
| Pantalla completa | `F11` o `Alt+Enter` (la ventana también se puede redimensionar y maximizar; recuerda su tamaño y en Ajustes → Escalado se elige Suave o Nítido para HiDPI) |
| Cerrar / reabrir el panel de fin de partida | `Esc` o "Cerrar" / "Resultado" |
| Revisar la partida terminada | `←` `→` `Inicio` `Fin`, la barra `|< < > >|`, click en una jugada de la lista, o deshacer (`Ctrl+Z` / ←): con la partida terminada no deshace jugadas, solo retrocede en la revisión |
| Recorrer la lista de jugadas | Rueda del mouse sobre la lista |
| Puzzle del día | Botón arriba a la derecha del menú. `H` pista, `S` ver solución, `N` otro puzzle, `Esc` volver |
| Estadísticas | Botón arriba a la izquierda del menú. "Reiniciar estadísticas" pide confirmación; `Esc` vuelve |
| Chess960 | Fila *Variante* del menú. Enroque: rey sobre su torre, o a g1/c1 (g8/c8) si no es una jugada normal del rey. "Nueva partida" sortea otra posición |
| Copiar FEN / PGN al portapapeles | `C` copia el FEN de la posición que se ve; `Shift+C` copia el PGN de la partida |

## Requisitos y cómo ejecutarlo

Python **3.9 o más nuevo** (CI usa 3.12).

Instalarlo como comando (las piezas y el logo vienen dentro del paquete):

```
pip install .
cabrechess
```

O directo desde el código, sin instalar:

```
pip install -r requirements.txt
python -m cabrechess
```

Para desarrollar conviene `pip install -e ".[dev]"`.

### Instalar con pip (próximamente)

Cuando esté publicado en PyPI alcanzará con:

```
pip install cabrechess
cabrechess
```

Todavía **no está publicado**; mientras tanto usá `pip install .` desde el repo.
Los pasos para publicarlo están en [docs/pypi/PUBLICAR.md](docs/pypi/PUBLICAR.md).

> En Linux, guardar PGN usa el diálogo de `tkinter`; si falta, instalá `python3-tk`.

## Tests y lint

Los tests corren sin pantalla (pygame en modo `dummy`):

```
pip install -r requirements-dev.txt
ruff check .
python -m pytest
```

Cubren el reloj, deshacer, el logo, el motor (encuentra mates en 1 y nunca devuelve
jugadas ilegales) y que el PGN exportado se pueda volver a leer con `chess.pgn`.
CI los corre en Ubuntu, Windows y macOS en cada push y PR.

## Descargar el ejecutable

Los builds se publican en [Releases](../../releases), cada uno con un archivo `.sha256`
para verificar que el archivo descargado es exactamente el que se generó a partir del
código fuente publicado en este repositorio.

**Windows**

```powershell
Get-FileHash CabreChess.exe -Algorithm SHA256
```

Compará el resultado con el contenido de `CabreChess.exe.sha256`. Hay dos formatos:

- **`CabreChess-win64.zip` (recomendado)**: descomprimilo y ejecutá
  `CabreChess\CabreChess.exe`. Arranca directo, sin extraerse a `%TEMP%`, y suele
  generar menos falsos positivos de antivirus.
- **`CabreChess.exe`**: un solo archivo. Cada vez que arranca se autoextrae a una
  carpeta temporal, y algunos antivirus (Avast CyberCapture / Escudo de
  comportamiento) desconfían de eso.

**Linux**

Descargá `CabreChess-linux64.tar.gz`, descomprimilo (`tar -xzf CabreChess-linux64.tar.gz`)
y ejecutá `./CabreChess/CabreChess`. Para verificar el checksum:

```
sha256sum -c CabreChess-linux64.tar.gz.sha256
```

**macOS (Apple Silicon)**

Descargá `CabreChess-macos-arm64.dmg`, abrilo y arrastrá `CabreChess.app` a Aplicaciones.
El build de CI es para Apple Silicon (M1 y posteriores). En un Mac Intel podés instalarlo
con `pip install .`. Para verificar el checksum:

```
shasum -a 256 -c CabreChess-macos-arm64.dmg.sha256
```

macOS puede avisar que la app no está firmada (igual que SmartScreen en Windows).
En ese caso: clic derecho → Abrir, o *Ajustes del Sistema → Privacidad y seguridad*.

**Verificar la procedencia (atestación de build)**

Desde la próxima versión, cada asset del release lleva una atestación de procedencia
firmada (SLSA, vía GitHub Artifact Attestations) que prueba que se compiló en GitHub
Actions a partir de este repositorio. Con la [CLI de GitHub](https://cli.github.com/):

```
gh attestation verify CabreChess.exe -R federicocabrera1978-svg/cabrechess
```

El juego no lanza procesos, no usa internet ni motores externos y no toca el
registro: el análisis y la IA corren dentro del mismo proceso (hay un test que lo
verifica). Los builds se hacen sin UPX.

¿Encontraste un problema de seguridad? No abras un issue público: seguí
[SECURITY.md](SECURITY.md) para reportarlo en privado.

### Por qué Windows o el antivirus pueden marcarlo como sospechoso

El ejecutable no está firmado con un certificado de firma de código (requiere una
identidad verificada y tiene costo). Los `.exe` generados con PyInstaller sin firmar
suelen dar falsos positivos en SmartScreen o en algunos antivirus, porque ese
empaquetado también lo usa malware. El release se genera automáticamente desde este
código fuente público con GitHub Actions (ver `.github/workflows/release.yml`), así que
cualquiera puede auditar exactamente qué se compiló.

Si Avast lo bloquea, podés reportarlo como falso positivo en su formulario oficial:
<https://www.avast.com/false-positive-file-form.php>.

Se solicitó firma de código gratuita para proyectos open source a
[SignPath Foundation](https://signpath.org/). Ver [CODE_SIGNING_POLICY.md](CODE_SIGNING_POLICY.md).

## Build local

```
pip install -r requirements-dev.txt
python tools/package.py
```

`tools/package.py` detecta el sistema y deja los archivos en `dist/`, con su `.sha256`.
En Windows arma el `.zip` onedir y el `.exe` onefile; en Linux, el `.tar.gz`; en macOS,
el `.dmg` con `CabreChess.app`. Los specs (`CabreChess-onedir.spec` y `CabreChess.spec`)
arrancan desde `packaging_entry.py` y empaquetan `cabrechess/assets/` (piezas y logo).
En Windows el ícono sale de `cabrechess.ico` y la versión de `version_info.txt`; en macOS
se genera un `.icns` a partir del PNG del logo.
El logo se regenera con `python tools/make_logo.py` (necesita Pillow).

## Estructura del código

```
cabrechess/
├── __init__.py    # API pública: CabreChess, SimpleEngine, main
├── __main__.py    # python -m cabrechess
├── constants.py   # tamaños de ventana, colores, glifos
├── engine.py      # motor propio (alfa-beta iterativo + quietud + MVV-LVA)
├── clock.py       # formato del reloj y resultado por bandera
├── chess960.py    # Chess960: posición al azar (0-959), enroque 960
├── pgn.py         # exportación e importación PGN/FEN
├── openings.py    # nombres de aperturas (ECO), búsqueda por posición
├── puzzles.py     # puzzle del día: carga, validación de jugadas y racha
├── puzzle_ui.py   # pantalla del puzzle del día
├── stats.py       # estadísticas locales (stats.json) y Elo estimado
├── stats_ui.py    # pantalla de estadísticas
├── sprites.py     # piezas cburnett / dibujadas, ícono, ubicación de assets
├── ui.py          # interfaz pygame (clase CabreChess, loop, eventos)
└── assets/        # piezas cburnett y logo (se instalan con el paquete)
```

## Créditos y licencia

- Piezas: set **cburnett** de Colin M.L. Burnett (GPLv2+), el mismo que usa Lichess.
  Ver `cabrechess/assets/pieces/cburnett/LICENSE`. El logo usa el caballo de ese set.
- Puzzles: [base pública de puzzles de Lichess](https://database.lichess.org/#puzzles),
  dominio público (**CC0**). Ver `cabrechess/assets/puzzles/lichess_puzzles.csv`.
- Código: **GPL-3.0-or-later**. Ver [LICENSE](LICENSE).

## Apoyar el proyecto

CabreChess es gratis y de código abierto. Si te gusta y querés bancar su desarrollo,
podés invitarme un café en [Ko-fi](https://ko-fi.com/federicocabrera). ☕

---

## English

**CabreChess** is a desktop chess game written in Python with `pygame` and `python-chess`,
inspired by Lichess.

**Features:** Spanish or English interface (*Ajustes → Idioma → English*, remembered in `settings.json`); play against a built-in AI (iterative-deepening alpha-beta with quiescence search and a per-move time limit, 3 levels, runs in a
background thread) as white, black or random; local 2-player mode; analysis mode with
evaluation bar and graph; Lichess-style time controls (1+0 to 15+10) and proper
flag-vs-insufficient-material handling; full undo (clocks, captures, eval); premoves,
drag and drop, promotion picker; PGN export; Chess960 / Fischer Random (random or chosen start position 0-959, also in analysis, shown in the move list, 960 castling by moving the king onto its rook, PGN with `Variant "Chess960"` + `FEN`, works vs the AI, Stockfish and 2 players); local stats vs the AI (wins/draws/losses per level and an estimated Elo, *Estadísticas* in the menu); Lichess cburnett pieces; Windows, Linux and macOS builds
produced reproducibly by GitHub Actions with a SHA-256 checksum.

**Saved games & analysis:** every finished game is stored automatically in a local SQLite database (`%APPDATA%\\CabreChess\\partidas.db` on Windows, `~/.cabrechess/` elsewhere); browse, open in analysis, export or delete them from *Partidas guardadas*. Analysis shows the best move (arrow + SAN) and evaluation using the built-in engine in-process; Stockfish can optionally be configured via `settings.json` (`stockfish_path`) or `CABRECHESS_STOCKFISH`; once configured it can also be picked as the opponent in the menu (*Rival IA*), with levels 1-6 mapped to its Skill Level.

**Controls:** click or drag to move · right-click/`Esc` cancels a premove · `Ctrl+Z` undo ·
`F` flip board · `M` mute/unmute sound · `T` board theme (brown, blue, green, grey) · `R` restart · `F11`/`Alt+Enter` fullscreen (window is resizable) · `Esc` closes the game-over panel / back to menu / quit · after the game, `←` `→` `Home` `End` or a click on a move review the moves · mouse wheel scrolls the move list · `C` copies the FEN, `Shift+C` the PGN. Right-click draws circles, right-drag draws arrows (`Shift` red, `Alt` blue, `Shift+Alt` yellow), like Lichess.

**Run it** (Python 3.9+):

```
pip install .
cabrechess          # or, without installing: python -m cabrechess
```

`pip install cabrechess` from PyPI is coming soon (not published yet).

**Tests:** `pip install -r requirements-dev.txt && ruff check . && python -m pytest`
(headless, SDL dummy driver). Windows, Linux and macOS builds are in [Releases](../../releases).

License: GPL-3.0-or-later. Pieces: cburnett by Colin M.L. Burnett (GPLv2+).

**Support:** CabreChess is free and open source. If you enjoy it, you can buy me a coffee
on [Ko-fi](https://ko-fi.com/federicocabrera). ☕
