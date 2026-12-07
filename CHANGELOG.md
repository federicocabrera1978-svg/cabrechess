# Changelog

Todos los cambios importantes de CabreChess se documentan en este archivo.
El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y el proyecto usa [versionado semántico](https://semver.org/lang/es/).

## [Unreleased]

### Paquete para PyPI (sin publicar todavía)
- `pyproject.toml` listo para PyPI: licencia SPDX (`GPL-3.0-or-later`, PEP 639)
  con `LICENSE` y la licencia de las piezas cburnett adentro, classifiers,
  keywords y links (repo, issues, CHANGELOG, Ko-fi). La descripción de pypi.org
  sale de `docs/pypi/descripcion.md`, con imágenes y links absolutos.
- El wheel trae todos los assets (piezas, logo, puzzles) como datos del paquete y
  se cargan desde el paquete instalado; el comando `cabrechess` queda instalado.
- Nuevo workflow `.github/workflows/pypi.yml` (solo manual, con opción TestPyPI)
  que publica con Trusted Publishing; no corre en push, PR ni tags.
- CI arma sdist + wheel, los valida con `twine check` e instala el wheel fuera del repo.
- Nueva guía `docs/pypi/PUBLICAR.md` con los pasos en pypi.org y sección
  «Instalar con pip (próximamente)» en el README.

## [1.7.0] - 2026-12-05

### Idiomas y seguridad

Interfaz completa en español e inglés, Chess960 con posición a elección,
topes de entrada y atestación de procedencia en el release.

### Kit para itch.io (sin publicar)
- Nueva carpeta `docs/itchio/` con todo para armar la página de itch.io:
  textos en español e inglés (descripción corta y larga, tags, «$0 or donate»
  con USD 3 sugerido y el link de Ko-fi), qué assets subir a qué canal, un
  script de butler que por defecto es un ensayo (`--push` para subir), una
  portada 630x500, capturas en inglés y el checklist paso a paso.
- Nuevo `tools/itchio_assets.py` que genera la portada y las capturas sin pantalla.

### README con GIF y capturas nuevas
- GIF animado de una partida contra la IA arriba del README (`docs/cabrechess.gif`,
  ~0,25 MB) y capturas regeneradas del menú, la partida, el análisis, el puzzle
  del día, Chess960, las estadísticas y el tiempo agotado.
- Nuevo `tools/capturas_readme.py`: genera el GIF y las capturas sin pantalla
  (driver SDL dummy + Pillow/ffmpeg), de forma determinista.

### Chess960 completo
- **Elegir la posición** en la fila *Variante* del menú: **Azar** (una distinta
  cada partida), **−** / **+** para recorrerlas o clic en el número para
  escribir una de 0 a 959. Se guarda en `settings.json`
  (`chess960_position`, `null` = azar); un valor fuera de rango vuelve a azar.
  La línea de info del menú muestra la posición elegida.
- **Análisis en 960**: con *Chess960* elegido, el botón *Análisis* del menú
  abre un tablero 960 (en la posición elegida o al azar), con el motor y las
  reglas de enroque 960.
- **Headers PGN**: `Variant "Chess960"`, `SetUp "1"` y `FEN` salen en ese orden
  (estándar PGN / Lichess); una posición clásica con FEN lleva `SetUp` antes de
  `FEN`. Un PGN de otro programa con FEN 960 pero sin `Variant` se corrige solo
  al cargarlo, para que los enroques se lean bien.

### Idioma español / inglés (C7, parte 2)
- En inglés ahora se traduce **toda** la interfaz: la partida (jugadores, turno,
  relojes, «IA pensando…», promoción, barra de revisión), el **análisis** (mejor
  jugada, evaluación), los **puzzles** (consignas, botones, temas de Lichess,
  racha), las **estadísticas** (tarjetas, tabla, notas, últimas partidas), los
  **diálogos** (abandonar, ofrecer tablas, reiniciar estadísticas, cargar FEN/PGN),
  los avisos, *Partidas guardadas*, los textos de fin de partida, las categorías
  de tiempo (Bullet/Blitz/Rapid/Classical) y los **nombres de los niveles** de la
  IA («Aficionado» → «Amateur»).
- Los **nombres de las aperturas** se muestran en inglés («Sicilian Defense:
  Najdorf Variation»); el header `Opening` del PGN sigue en castellano.
- Tests nuevos que dibujan cada pantalla en inglés y fallan si queda una palabra
  en castellano, y que cada clave tenga los dos idiomas con los mismos campos.

### Idioma español / inglés (C7, parte 1)
- Nuevo módulo `cabrechess/i18n.py` con un diccionario de textos
  (`{clave: {"es": ..., "en": ...}}`), la función `t(clave, **formato)` y
  `set_language` / `get_language`. Si falta una traducción se usa el español
  y, si tampoco está, la clave.
- Nueva fila **Idioma** en Ajustes: **Español** / **English**. Cambia al
  instante y se guarda en `settings.json` (`language`, por defecto `"es"`;
  un valor desconocido vuelve a español).
- El **menú principal** y la pantalla de **Ajustes** ya se muestran en el
  idioma elegido (botones, filas de opciones, temas del tablero, pie de
  versión). La partida, el análisis, los puzzles y las estadísticas se
  traducen en la parte 2.

### Política de seguridad
- Nuevo `SECURITY.md` (español e inglés): versiones con soporte, cómo reportar
  una vulnerabilidad con el reporte privado de GitHub y tiempos de respuesta.

### Topes y validación de entradas
- **PGN**: se rechazan archivos o textos de más de 1 MB y archivos con más de
  200 partidas (se sigue abriendo la primera); la línea principal se corta a
  las 1000 medias jugadas. Un `.pgn` en Latin-1 (ChessBase viejo) o con BOM ya
  no rompe la carga, y elegir una carpeta da un mensaje en vez de un error.
- **FEN**: máximo 100 caracteres, solo caracteres de FEN, espacios de más
  tolerados, y las posiciones imposibles (sin rey, peones en la última fila,
  el bando que no mueve en jaque, etc.) se rechazan con el motivo.
- **Ruta de Stockfish**: antes de lanzarlo se valida que sea un archivo
  regular existente y ejecutable (en Windows, un `.exe`; nada de `.bat`), sin
  caracteres de control; un nombre suelto se busca en el `PATH`. Se lanza
  siempre como lista de argumentos, sin shell. Si la ruta es inválida, el
  análisis y el rival vuelven al motor propio con el aviso
  «Ruta de Stockfish inválida».

### Seguridad del pipeline de release
- El workflow de release genera una **atestación de procedencia** (SLSA, con
  `actions/attest-build-provenance`) para los cuatro assets. Se verifica con
  `gh attestation verify <archivo> -R federicocabrera1978-svg/cabrechess`.
- Todas las actions de CI y release quedan **fijadas a un commit SHA** con la
  versión en un comentario; Dependabot sigue actualizándolas.
- Permisos mínimos: el release corre con `contents: read` por defecto y solo el
  job `publish` pide `contents`, `id-token` y `attestations: write`.
- Nuevo test `tests/test_workflows.py` que falla si una action queda sin fijar.

## [1.6.0] - 2026-11-30

### Estadísticas y Chess960

Estadísticas locales con Elo estimado, Chess960 y una ventana
redimensionable que recuerda su tamaño, con escalado Nítido para
pantallas HiDPI.

### Ventana redimensionable y HiDPI (A9)
- La ventana **recuerda su tamaño** y si quedó **maximizada**: se guarda solo en
  `settings.json` (`window_size`, `window_maximized`) cuando se deja de
  arrastrar el borde y al salir, y se restaura al abrir (acotado al escritorio
  y al mínimo de 770x546). Un valor roto en `settings.json` se ignora.
- Nuevo ajuste **Escalado** en Ajustes: **Suave** (por defecto, ocupa todo el
  espacio posible) o **Nítido (HiDPI)**, que usa escalas enteras (1x, 2x, 3x)
  con vecino más cercano: en pantallas 4K/HiDPI el tablero y el texto se ven
  con bordes definidos en vez de borrosos. Se guarda en `scale_mode`.
- Con la ventana apenas más grande que el juego (hasta +6%) se dibuja 1:1 con
  un borde fino en vez de reescalar, para no perder nitidez.
- Se manejan `WINDOWMAXIMIZED` / `WINDOWRESTORED` además de `VIDEORESIZE` y
  `WINDOWSIZECHANGED`.
- Corregido: el resaltado de los botones de carga del menú usaba la posición
  del mouse sin escalar y fallaba con la ventana redimensionada.
- `tools/capturas_ventana.py` genera capturas sin pantalla a varios tamaños.
- Tests nuevos en `tests/test_ventana_redimensionable.py` (viewport, ida y
  vuelta de coordenadas, clicks, flechas con click derecho, persistencia).
### Chess960 / Fischer Random (B11, parte 2)
- Nueva fila **Variante** en el menú: *Clásico* o *Chess960*. Vale para
  *Jugar contra IA* y *2 Jugadores* y se recuerda (`variant` en
  `settings.json`). El modo *Análisis* desde el menú sigue arrancando en la
  posición clásica.
- Cada partida nueva de Chess960 (también con el botón de nueva partida)
  arranca en una de las **960 posiciones al azar**, generadas con
  python-chess. El **número de posición** (0 a 959; la 518 es la clásica) se
  ve arriba de la lista de jugadas, en lugar del nombre de la apertura.
- **Enroque 960**: se lleva el rey **sobre su torre** (clic o arrastre), o a
  su **casilla final** (g1/c1, g8/c8) cuando esa casilla no es además una
  jugada normal del rey. Se marcan como destino la casilla final del rey y la
  torre, y la animación sigue moviendo las dos piezas. Funciona con premoves y
  deshacer.
- **PGN**: las partidas 960 se exportan con `Variant "Chess960"`, `FEN` y
  `SetUp "1"` (también la 518), sin `ECO`/`Opening`. *Cargar PGN* y las
  *Partidas guardadas* las abren con las reglas 960, y *Cargar FEN* detecta un
  FEN de Chess960 (enroque `KQkq` con torres fuera de lugar o tipo `HAha`).
- **IA**: el motor propio juega 960 sin cambios (usa las jugadas legales de
  python-chess). Con **Stockfish**, python-chess activa `UCI_Chess960` solo;
  si el motor no lo soporta, juega el motor propio y se avisa.
- **Estadísticas**: las partidas 960 contra la IA cuentan igual que las
  clásicas en los totales, la tabla por nivel y el Elo estimado (el rival es
  el mismo), y se guardan con `"variant": "chess960"` en `stats.json`. La
  tabla suma una fila **Chess960 (incluidas)** con su detalle y las últimas
  partidas marcan "960". Los `stats.json` anteriores siguen valiendo.
- El menú se compactó un poco para que entre la fila nueva (y la de *Rival
  IA* cuando hay Stockfish); captura nueva en `docs/screenshots/chess960.png`
  y `menu.png` actualizada.
- Tests nuevos en `tests/test_chess960.py` (las 960 posiciones, enroque 960 de
  los dos lados, prioridad de la jugada normal, PGN ida y vuelta, FEN 960,
  menú, IA propia, Stockfish con `UCI_Chess960`, estadísticas y dibujo).

### Estadísticas locales (B11, parte 1)
- Nuevo botón **Estadísticas** arriba a la izquierda del menú. Muestra las
  partidas jugadas contra la IA, victorias, empates, derrotas y puntaje, una
  tabla **por nivel de IA** (1 a 6, con el Elo asignado a cada nivel), las
  últimas 5 partidas y un **Elo estimado** local.
- Cada partida terminada contra la IA se anota sola en `stats.json` (misma
  carpeta que `settings.json`): resultado, nivel, color, motor (CabreChess o
  Stockfish), control de tiempo, motivo y fecha. No cuentan las partidas de
  2 jugadores, el modo análisis ni las partidas cargadas (PGN o base).
- Elo estimado: fórmula Elo estándar con K = 32, empezando en 1200, partida por
  partida contra el Elo de cada nivel (600 a 2000 el motor propio; las de
  Stockfish usan su propia tabla y se muestran aparte). Con menos de 10
  partidas se marca como provisional.
- **Reiniciar estadísticas** pide confirmación. Si `stats.json` está roto, el
  juego no falla: lo aparta como `stats.json.corrupto` y empieza de cero.
- Tests nuevos en `tests/test_estadisticas.py`.

## [1.5.0] - 2026-11-20

### Relojes y puzzles

Relojes con incremento como en Lichess, un puzzle táctico por día y
descargas nuevas para Linux y macOS.

### Builds para Linux y macOS (D4)
- El workflow de release ahora arma, además del `.exe` y el `.zip` de Windows,
  un `.tar.gz` para Linux (`CabreChess-linux64.tar.gz`) y un `.dmg` con
  `CabreChess.app` para macOS Apple Silicon (`CabreChess-macos-arm64.dmg`).
  Cada archivo trae su checksum SHA-256.
- El empaquetado queda en `tools/package.py`. El CI también lo corre en
  Ubuntu, Windows y macOS, y los tests cubren las tres plataformas.

### Controles de tiempo estilo Lichess (B10, parte 1)
- La fila **Tiempo** del menú ahora ofrece los controles clásicos de Lichess
  con su incremento: **1+0** y **2+1** (bala), **3+2** y **5+3** (blitz),
  **10+5** y **15+10** (rápidas). Antes eran 1/3/5/10 minutos, siempre con +3 s.
- Debajo de las opciones se ve la **categoría** (Bala, Blitz, Rápida o Clásica,
  calculada como Lichess: base + 40 × incremento) y el incremento por jugada.
- El control elegido **se recuerda** entre sesiones (`time_control` en
  `settings.json`). A mano se puede poner uno **personalizado**, por ejemplo
  `"7+4"` (1 a 180 minutos, 0 a 60 s), y aparece como opción extra en el menú.
- Cambio: el control por defecto pasa a ser **3+2** (antes 3 min +3 s).
- El encabezado PGN `TimeControl` y la IA usan el incremento real del control.
- Tests nuevos en `tests/test_controles_tiempo.py`.

### Puzzle del día (B10, parte 2)
- Nuevo botón **Puzzle del día** arriba a la derecha del menú: una táctica por
  día, siempre la misma para la misma fecha, con su **rating** y sus **temas**
  (mate en 1, ataque doble, clavada…).
- Como en Lichess, el rival hace la primera jugada solo; vos tenés que
  encontrar el resto y el rival responde automáticamente. Mensajes
  **"¡Correcto!"** / **"No es la jugada"**; si das otro mate distinto al de la
  solución, también vale.
- Botones **Pista** (marca la pieza a mover), **Ver solución** (flecha y la
  juega), **Otro puzzle** (uno al azar que todavía no resolviste), **Puzzle del
  día** y **Menú**. Atajos: `H`, `S`, `N`, `F` y `Esc`.
- Se guardan en `settings.json` los puzzles resueltos y la **racha** de días
  seguidos resolviendo el del día (y la mejor racha).
- Trae **96 puzzles reales** de la [base pública de puzzles de
  Lichess](https://database.lichess.org/#puzzles) (dominio público, **CC0**),
  entre 900 y 2000 de rating, repartidos por tema y dificultad
  (`cabrechess/assets/puzzles/lichess_puzzles.csv`, generado con
  `tools/sample_puzzles.py`).

## [1.4.0] - 2026-11-13

### Tablero vivo

El tablero cobra vida: flechas y círculos, enroque y capturas animados,
y un menú renovado con Ajustes.

### Menú renovado con Ajustes (A7)
- Nuevo botón **Ajustes** abajo a la izquierda del menú, con una pantalla
  propia para elegir **tablero** (con muestra de colores), **sonido**,
  **color contra la IA**, **cada cuánto aparece el aviso de Ko-fi** y, si hay
  Stockfish configurado, el **rival IA**. Todo se guarda solo en
  `settings.json` y hay una **vista previa** del tablero con el tema y el color.
- El **color contra la IA** ahora se recuerda entre sesiones (`player_color`),
  también si se elige en el menú principal.
- **Transiciones suaves**: al cambiar de pantalla (menú, ajustes, partidas
  guardadas, partida) la nueva aparece con un fundido corto.
- Arreglo: la **versión** del juego no se veía en el menú (el código que la
  dibujaba nunca se ejecutaba).
- Nuevo módulo `cabrechess/transitions.py` y tests en `tests/test_menu_ajustes.py`.

### Animar el enroque y la captura (A8, parte 2)
- En el **enroque** ahora se deslizan **las dos piezas**: el rey y la torre
  llegan juntas a su casilla (antes la torre aparecía de golpe).
- La **pieza capturada se desvanece** en su casilla mientras llega la que
  captura, también al **capturar al paso** (el peón se desvanece en su casilla
  real, no en la de destino).
- Arreglo: la captura al paso ahora suma el peón al material capturado y
  muestra las partículas de captura.
- Nuevo módulo `cabrechess/animation.py` y tests en
  `tests/test_animar_enroque_captura.py`.

### Flechas y círculos con click derecho (A8, parte 1)
- Como en Lichess: **click derecho** en una casilla dibuja un **círculo** y
  **arrastrar con el click derecho** dibuja una **flecha** (se ve mientras se
  arrastra). Sirve en partidas, contra la IA, en análisis y al revisar.
- Colores: verde por defecto, **Shift** o **Ctrl** rojo, **Alt** azul y
  **Shift+Alt** amarillo. Repetir la misma forma la borra; con otro color la cambia.
- Se borran con un **click izquierdo en el tablero**, al mover, deshacer o
  pasar a otra jugada en la revisión (cada forma queda en su posición).
- El click derecho sigue cancelando el premove.
- Nuevo módulo `cabrechess/shapes.py` y tests en `tests/test_flechas_circulos.py`.

## [1.3.0] - 2026-11-07

### Apoyar en Ko-fi
- Nuevo botón **Apoyar en Ko-fi** (con una tacita) en la esquina inferior
  derecha del menú: abre https://ko-fi.com/federicocabrera en el navegador del
  sistema. Si no se puede abrir, copia el link al portapapeles y lo avisa.
- Aviso **discreto y opcional** debajo del panel de fin de partida
  ("¿Te gusta CabreChess? Apoyalo en Ko-fi.") con **Apoyar** y **Ahora no**.
  Aparece como mucho una vez cada N partidas jugadas (vs IA o PvP) y se va con
  *Ahora no*, *Cerrar* o Esc. No aparece al abrir partidas guardadas ni en análisis.
- `settings.json`: `support_prompt_every` (por defecto 5; `0` lo apaga) y
  `support_games` (contador que lleva el juego).
- Nuevo módulo `cabrechess/support.py`. `webbrowser` se importa recién al hacer
  click (nunca al arrancar); el test de "sin procesos externos" lo verifica.
  Tests en `tests/test_apoyar_kofi.py`.

### Marcar errores al terminar la partida (parte de B9)
- Al terminar la partida (o al abrir una terminada desde PGN o Partidas
  guardadas) se analiza cada posición en segundo plano con el motor propio y se
  marcan en la lista de jugadas las **imprecisiones (?!)**, los **errores (?)** y
  los **errores graves (??)**, en amarillo, naranja y rojo.
- Criterio de Lichess: se mide cuánto bajan las chances de ganar del bando que
  movió (caída de 0,1 / 0,2 / 0,3), así no se marca como error una jugada en una
  posición que ya estaba ganada o perdida por mucho.
- Debajo de la lista, el **conteo por bando** (o el progreso mientras analiza).
- **Guardar PGN** y **Shift+C** exportan las marcas como NAG (`$6`, `$2`, `$4`).
- En análisis con la partida terminada, el gráfico de evaluación sube y ya no
  pisa la barra de revisión.
- Nuevo módulo `cabrechess/review.py` y tests en `tests/test_marcar_errores.py`.

## [1.2.0] - 2026-10-30

Mejor rival: IA más fuerte con 6 niveles, Stockfish opcional como oponente,
cargar/exportar PGN y FEN, e historial navegable al terminar la partida.

### Versión
- La versión pasa a **1.2.0** (`cabrechess/_version.py`, menú, `.exe` y
  notas del release de GitHub).

### Historial navegable y portapapeles (B8)
- Con la partida terminada, **click en una jugada** de la lista para ver la
  posición después de ella (la jugada bajo el mouse se marca). Click en la
  última vuelve a la posición final.
- La **rueda del mouse** sobre la lista la recorre en partidas largas; al
  cambiar de jugada vuelve a seguir la jugada activa.
- **`C` copia el FEN** de la posición que se ve en pantalla (también la que se
  está revisando) y **`Shift+C` copia el PGN** de la partida. Usa el
  portapapeles de pygame y, si no está, el de tkinter; si ninguno anda, avisa.
- La lista usa una sola definición de posiciones para dibujar y para los clicks.
- Tests en `tests/test_historial_navegable.py`.

### PGN: cargar archivo y FEN (B6)
- En el menú hay **Cargar PGN** y **Cargar FEN**. El PGN se abre con el diálogo de
  archivo; el FEN se pega en un cuadro de texto. Ambos entran en modo análisis con
  la barra de revisión (◀ ▶) lista.
- La exportación PGN pasa a usar `chess.pgn` (sigue incluyendo `TimeControl` y
  `Termination`). Las partidas de la base de datos se abren con la misma rutina.
- Tests en `tests/test_pgn_cargar.py`.

### Stockfish como rival (opcional, B4)
- Si configuraste `stockfish_path` en `settings.json` (o la variable
  `CABRECHESS_STOCKFISH`), el menú muestra una fila nueva **Rival IA:
  CabreChess / Stockfish**. Sin ruta configurada la fila no aparece y todo
  sigue igual que antes (el juego no lanza ningún programa externo).
- Con Stockfish elegido, los 6 niveles del menú usan el `Skill Level` de
  Stockfish (0, 3, 6, 10, 15 y 20) y el mismo tope de tiempo por jugada que el
  motor propio, recortado por el reloj.
- La elección se guarda en `settings.json` (`"ai_engine": "cabrechess" | "stockfish"`).
- El panel, el modo ("vs Stockfish (nivel N)"), el aviso "Stockfish pensando…",
  la base de partidas y el PGN muestran "Stockfish (nivel N)" como jugador.
- Se usa un solo proceso de Stockfish para toda la sesión y se cierra al salir
  o al volver a elegir CabreChess.
- Si Stockfish no arranca o falla, esa jugada (y el resto de la partida) la hace
  el motor propio y aparece el aviso "Stockfish no respondió: juega el motor propio".
- Tests nuevos en `tests/test_rival_stockfish.py`, con un motor UCI de mentira
  (`tests/fake_uci.py`) para no depender de tener Stockfish instalado. El test de
  "sin procesos externos" ahora verifica que `cabrechess.stockfish` solo se importa
  dentro de funciones (nunca al cargar el juego).

### IA: seis niveles y mejor evaluación (segunda parte de B3)
- El menú tiene **6 niveles de IA** en vez de Fácil/Normal/Difícil:
  1 Principiante, 2 Novato, 3 Aficionado (por defecto), 4 Club, 5 Fuerte y
  6 Experto. Debajo de las opciones se ve el nombre del nivel elegido.
- Cada nivel tiene su profundidad máxima y su tope de tiempo por jugada
  (0,3 / 0,5 / 1 / 1,5 / 2,5 / 4 s). Los niveles 1 a 4 suman un poco de azar al
  puntaje de cada jugada, así a veces eligen una peor, como una persona de ese
  nivel; los niveles 5 y 6 juegan siempre su mejor jugada. Ningún nivel deja
  pasar un mate en 1.
- **Tablas de posición para todas las piezas** (alfiles, torres, dama y rey, que
  antes solo tenían peones y caballos). En el medio juego el rey prefiere
  quedarse enrocado; en el final va al centro.
- La búsqueda de quietud sigue solo capturas: así la IA ya no posterga una
  coronación segura por una jugada de rey.
- Calibración rápida: 4 partidas por cruce entre niveles vecinos. El nivel más
  alto sacó 4/4 (2 contra 1), 4/4 (3 contra 2), 3,5/4 (4 contra 3), 2,5/4 (5
  contra 4) y 3,5/4 (6 contra 5). Todavía no hay una medición de Elo.
- Tests nuevos en `tests/test_niveles_ia.py`.

### IA: búsqueda nueva (primera parte de B3)
- El motor busca con **profundización iterativa** y **tope de tiempo por jugada**:
  Fácil 0,5 s, Normal 1,5 s y Difícil 3 s. "Difícil" ya no se queda 15 s o más
  pensando en el medio juego.
- El tope se recorta con el reloj de la IA (más o menos 1/30 de lo que le queda
  más medio incremento), así no pierde por tiempo en partidas cortas.
- **Búsqueda de quietud**: sigue los cambios de piezas hasta una posición
  tranquila. La IA ya no entrega la dama por un peón defendido ni se deja comer
  piezas en "Fácil".
- **Orden de jugadas MVV-LVA** (primero la víctima más valiosa con el atacante
  más barato) y la mejor jugada de la iteración anterior: la poda corta antes y
  llega más profundo en el mismo tiempo.
- Entre dos mates elige el más corto, y reconoce tablas por repetición y por la
  regla de 50 dentro de la búsqueda.
- Al cancelar (deshacer, reiniciar o caída de bandera) el hilo de la IA deja de
  calcular enseguida, en vez de terminar la búsqueda y descartarla.
- En 6 partidas de prueba contra el motor anterior (los dos en "Normal"), el
  nuevo ganó 4 y empató 2.
- Tests nuevos en `tests/test_motor_busqueda.py`.

## [1.1.0] - 2026-10-23

Primera versión publicada.

### Versión
- La versión sale de un solo lugar (`cabrechess/_version.py`): el menú, el
  paquete y el `.exe` muestran 1.1.0 (antes el menú decía "v1.0.0" a mano y el
  paquete 0.1.0).
- El release de GitHub publica como notas la sección de esta versión del
  CHANGELOG y falla si la etiqueta no coincide con la versión del código.

### Temas de tablero
- Cuatro **temas de tablero** con los colores de Lichess: Marrón (el de siempre),
  Azul, Verde y Gris. Las piezas siguen siendo las cburnett.
- Tecla **`T`** para pasar al siguiente tema; muestra el nombre en un aviso y se
  recuerda en `settings.json` (`"board_theme": "marron" | "azul" | "verde" | "gris"`).
- Las letras y números de las coordenadas usan los colores del tema elegido.
- Un valor desconocido en `settings.json` vuelve al tema Marrón.

### Abandonar y tablas
- Botones **Abandonar** (bandera, con confirmación) y **Ofrecer tablas** (½) en
  el panel, solo durante una partida vs IA o de 2 jugadores.
- Contra la IA, la oferta se acepta si la IA va perdiendo por 1 peón o más, o si
  la posición está pareja (±0,3) desde la jugada 30; si no, "La IA rechaza las
  tablas". En 2 jugadores, el rival acepta o rechaza en un diálogo.
- Una oferta por jugada: después de un rechazo hay que mover para volver a ofrecer.
- Nuevos carteles "Ganan las blancas/negras por abandono" y "Tablas por acuerdo";
  se guardan en la base de partidas y en el PGN con el resultado correcto.
- Los botones del panel tienen una sola definición para dibujar y para los clicks
  (antes estaban duplicados).

### Sonidos
- **Sonidos** al mover, capturar, enrocar, dar jaque y al terminar la partida
  (mate, ahogado, tiempo o tablas), más un aviso cuando a tu reloj le quedan
  10 segundos. Se sintetizan dentro del juego: no hay archivos de audio ni
  licencias de terceros.
- Tecla **`M`** para silenciar o reactivar el sonido; la preferencia se guarda
  en `settings.json` (`"sound": true/false`).
- Al abrir una partida guardada no suena nada mientras se reconstruye.
- Sin dispositivo de audio el juego sigue funcionando en silencio.

### Partidas guardadas, análisis y relojes
- **Relojes congelados** al terminar la partida, por cualquier motivo: un único
  `end_game()` guarda los tiempos finales, y la jugada que termina la partida ya
  no suma incremento.
- **Barra de revisión siempre visible** al cerrar el panel o elegir
  "Revisar / Analizar" (antes recién aparecía al retroceder una jugada).
- **Carteles de resultado** claros: "¡Jaque mate! Ganan las blancas", "Ganan las
  negras por tiempo", "Tablas por ahogado / triple repetición / regla de 50
  movimientos / material insuficiente"…
- **Base de partidas** (SQLite) con autoguardado de cada partida terminada y
  pantalla **Partidas guardadas** (abrir en análisis, exportar PGN, borrar).
- **Mejor jugada** en análisis/revisión (flecha + SAN + evaluación), calculada en
  segundo plano con el motor propio. Stockfish opcional vía `settings.json`.
- PGN: `[Result]` correcto en derrotas por tiempo, `[Termination]`,
  `[TimeControl]`, y `[SetUp]/[FEN]` si la partida no arrancó de la posición inicial.

### Análisis post-partida
- Con la partida terminada, **deshacer ya no deshace jugadas ni devuelve
  tiempo**: resultado y relojes quedan congelados. El botón ← y `Ctrl+Z` solo
  retroceden en la revisión (junto con `|< < > >|` y las flechas).
  Se elimina el comportamiento anterior "deshacer después del mate reabre la partida".
- Panel de fin de partida: **Guardar PGN** y **Revisar / Analizar**.
- En la revisión se muestra la barra de evaluación de la posición mirada
  (en cualquier modo) y el nombre de la apertura (ECO).

### Agregado
- **Nombre de la apertura** (código ECO + nombre en castellano) arriba de la
  lista de jugadas, también al revisar la partida. Se busca por posición, así
  que reconoce transposiciones. El PGN exportado suma los headers `ECO` y
  `Opening`.
- **Panel de fin de partida** con resultado y opciones: Guardar PGN, Revisar
  partida, Nueva partida y Cerrar. `Esc` lo cierra y deja ver el tablero final;
  el botón "Resultado" lo vuelve a abrir.
- **Revisión de la partida terminada**: navegar jugada por jugada con `←` `→`
  `Inicio` `Fin` o la barra `|< < > >|`; se resalta la jugada en la lista.
- **Ventana redimensionable**, maximizable y **pantalla completa con F11**. El
  juego se escala manteniendo la proporción (con barras negras) y el mouse se
  mapea bien a cualquier tamaño. Tamaño mínimo 770x546.
- Guardar PGN sin tkinter: si no hay diálogo de archivo, se guarda en
  `~/Documents/CabreChess/CabreChess_AAAAMMDD_HHMMSS.pgn`.

### Corregido
- Builds de Windows sin UPX (fuente común de falsos positivos de antivirus) y
  nuevo build **onedir** (`CabreChess-win64.zip`, `CabreChess-onedir.spec`)
  que no se autoextrae a `%TEMP%`; CI y release publican ambos formatos.
- Test que garantiza que el paquete no lanza subprocesos ni usa red, registro
  o motores externos (el análisis es 100% en el proceso).
- Al terminar la partida aparecía un menú que no se podía cerrar.
- Windows: el proceso declara DPI awareness (no más ventana borrosa o
  limitada con escalado 125/150%); tamaño inicial según el escritorio;
  pantalla completa a la resolución del escritorio; también `Alt+Enter`.
- Se maneja `WINDOWSIZECHANGED` además de `VIDEORESIZE`.
- `Esc` con la partida terminada ya no vuelve al menú (borraba la partida):
  reabre el panel.
- Medio segundo de gracia antes de aceptar clicks en el panel de fin de
  partida, para que el click de la última jugada no toque "Nueva partida".
- Triple repetición y regla de 50 movimientos terminan la partida (como Lichess).
- Si se cae la bandera mientras piensa la IA, se cancela la búsqueda.

### Cambiado
- `cabrechess.py` se partió en el paquete `cabrechess/` (`constants`, `engine`,
  `clock`, `pgn`, `sprites`, `ui`, `__main__`) sin cambiar el comportamiento.
  Se ejecuta con `cabrechess` o `python -m cabrechess`.
- `assets/` se movió a `cabrechess/assets/` y se declara como package data:
  `pip install .` (no editable) ya trae las piezas y el logo.
- PyInstaller arranca desde `packaging_entry.py` y empaqueta `cabrechess/assets`.
- CI: chequeo de `pip install .` fuera del repo y build del `.exe` con el spec.
- Tests nuevos de `clock`, `pgn` y ubicación de assets.

### Pulido para portfolio
- README reescrito: funcionalidades, controles, requisitos, badges, capturas y
  sección en inglés. Capturas de desarrollo movidas a `docs/screenshots/dev/`.
- CI (`.github/workflows/ci.yml`): ruff + pytest en Ubuntu y Windows.
- `pyproject.toml` con el comando `cabrechess` y configuración de ruff;
  `requirements-dev.txt` separado (pyinstaller, pytest, ruff).
- Tests nuevos: el motor encuentra mates en 1, nunca devuelve jugadas ilegales,
  y el PGN exportado se vuelve a leer con `chess.pgn`.
- `.github/FUNDING.yml` como plantilla comentada.

### Corregido
- Elección de fuente: `SysFont` nunca falla, así que ahora se verifica con
  `match_font` que la fuente esté instalada.
- Acceso al resultado de la IA protegido con un lock entre el hilo de búsqueda
  y el loop principal (`cancel_ai_search`).
- `except:` pelados reemplazados por excepciones concretas.
- Docstring de `SimpleEngine` que mencionaba Stockfish (no se usa).
- Imports y variables sin usar; PGN separado en `build_pgn()` (testeable).

### Agregado
- Elegir color contra la IA desde el menú: **Blancas**, **Negras** o **Azar**.
  Si jugás con negras, el tablero se gira solo y la IA hace la primera jugada.
- Íconos dibujados con primitivas de pygame (reiniciar, girar, deshacer,
  guardar, menú, análisis, reloj, tablas y mate): ya no dependen de la fuente
  del sistema.
- Set de piezas **cburnett** (Lichess / Colin M.L. Burnett, GPLv2+): 12 PNG
  en `assets/pieces/cburnett/` (convertidos desde los SVG oficiales). Créditos
  y licencia en `assets/pieces/cburnett/LICENSE`.
- **Logo e ícono de CabreChess** (caballo cburnett sobre casillas en los tonos
  de Lichess) en `assets/logo/`: ícono de la ventana, ícono del `.exe` (`.ico`
  de 16 a 256 px) y banner del README. Se regeneran con `tools/make_logo.py`.
- Metadatos de versión del `.exe` de Windows (`version_info.txt`): nombre,
  descripción, versión y licencia en Propiedades > Detalles.
- Primeros tests automáticos con `pytest` en `tests/` (reloj y deshacer),
  que corren sin pantalla.

### Cambiado
- Todas las piezas del tablero, arrastre, animación, fantasma de premove,
  franja de capturadas, menú de promoción, paneles de jugador e íconos del
  menú usan ahora el set cburnett (escalado con `smoothscale`). Si faltan
  los PNG, se cae al dibujo procedural anterior como respaldo.
- Peones, rey, dama, torre, alfil y caballo dibujados en código quedan como
  fallback (contorno, degradé marfil/grafito, brillo y sombra).
- El incremento del reloj se suma en todas las jugadas, también en la
  primera, y ya no tiene el tope de "tiempo inicial + 60 s".

### Corregido
- El workflow de release compilaba con `pyinstaller cabrechess.py` y dejaba
  afuera la carpeta `assets/`: el `.exe` publicado no traía las piezas
  cburnett. Ahora compila con `CabreChess.spec`.
- Los íconos 💾 (Guardar), ⬜/⬛ (Turno) y ⏱/⚖ (fin de partida) se veían como
  rectángulos vacíos.
- Las letras de columna a–h no se veían: se dibujaban con el mismo color que la
  casilla y debajo de las piezas. Ahora las coordenadas van encima de las piezas
  y con el color contrario a la casilla.
- Textos superpuestos en el menú: "Dificultad IA:" y "Tiempo:" quedaban tapados
  por los botones. Ahora las etiquetas tienen su propia columna y el dibujo y
  los clics usan el mismo layout.
- El "+0" de la barra de evaluación se pisaba con el panel del jugador.
- Los paneles de jugador siguen al tablero cuando se gira.
- El reloj ya no se congela mientras piensa la IA: la IA gasta su propio
  tiempo y puede perder por tiempo. Si se le cae la bandera, no mueve después.
- Si se reinicia o se deshace mientras la IA piensa, el resultado viejo de la
  búsqueda se descarta.
- Deshacer (`Ctrl+Z` o el botón ←) ahora restaura todo: relojes, piezas
  capturadas, evaluación y gráfico del modo Análisis, y borra premoves y
  partículas pendientes. Antes las capturas y los relojes quedaban como
  estaban.
- Deshacer también funciona mientras la IA piensa: cancela la búsqueda y
  vuelve a tu jugada. En vs IA siempre vuelve hasta que te toca a vos (también
  jugando con negras).
- Si a un jugador se le acaba el tiempo y el rival no tiene material para dar
  mate (por ejemplo, rey solo), la partida es **tablas** y no victoria
  (regla FIDE 6.9).
- Las partículas de jaque no aparecían si el rey estaba en a1.

[Unreleased]: https://github.com/federicocabrera1978-svg/cabrechess/compare/v1.7.0...HEAD
[1.7.0]: https://github.com/federicocabrera1978-svg/cabrechess/releases/tag/v1.7.0
[1.6.0]: https://github.com/federicocabrera1978-svg/cabrechess/releases/tag/v1.6.0
[1.5.0]: https://github.com/federicocabrera1978-svg/cabrechess/releases/tag/v1.5.0
[1.4.0]: https://github.com/federicocabrera1978-svg/cabrechess/releases/tag/v1.4.0
[1.3.0]: https://github.com/federicocabrera1978-svg/cabrechess/releases/tag/v1.3.0
[1.2.0]: https://github.com/federicocabrera1978-svg/cabrechess/releases/tag/v1.2.0
[1.1.0]: https://github.com/federicocabrera1978-svg/cabrechess/releases/tag/v1.1.0
