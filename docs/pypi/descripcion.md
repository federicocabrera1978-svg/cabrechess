<p align="center">
  <img src="https://raw.githubusercontent.com/federicocabrera1978-svg/cabrechess/master/cabrechess/assets/logo/banner.png" alt="CabreChess" width="520">
</p>

# CabreChess

Ajedrez de escritorio hecho con `pygame` y `python-chess`, inspirado en Lichess.
Por Federico Cabrera. *Desktop chess game inspired by Lichess (English below).*

<p align="center">
  <img src="https://raw.githubusercontent.com/federicocabrera1978-svg/cabrechess/master/docs/cabrechess.gif" alt="Partida contra la IA" width="720">
</p>

## Instalar

```
pip install cabrechess
cabrechess
```

También anda `python -m cabrechess`. Necesita Python 3.9 o más nuevo. Las piezas,
el logo y los puzzles vienen dentro del paquete. En Linux, guardar PGN usa el diálogo
de `tkinter`; si falta, instalá `python3-tk`.

## Qué trae

- Contra la IA (motor propio, seis niveles) con blancas, negras o al azar, o 2 jugadores en la misma compu.
- Modo análisis con mejor jugada, barra y gráfico de evaluación; errores marcados al terminar.
- Reloj estilo Lichess, premoves, arrastrar y soltar, deshacer completo, flechas y círculos.
- Exportar y cargar PGN/FEN, partidas guardadas en una base local, nombre de la apertura (ECO).
- Puzzle del día (base pública de Lichess, CC0), estadísticas locales con Elo estimado.
- Chess960, Stockfish opcional, interfaz en español o inglés.

Ejecutables para Windows, Linux y macOS (con checksum SHA-256) en
[Releases](https://github.com/federicocabrera1978-svg/cabrechess/releases).

## English

**CabreChess** is a desktop chess game (Python, `pygame`, `python-chess`) inspired by Lichess:
play the built-in AI (six levels) or a friend, analysis mode with evaluation bar and graph,
Lichess-style clocks, PGN/FEN import and export, saved games, daily puzzle, local stats,
Chess960, optional Stockfish and a Spanish or English interface
(*Ajustes → Idioma → English*). Install with `pip install cabrechess` and run `cabrechess`.

## Licencia / License

Código: **GPL-3.0-or-later**. Piezas: set **cburnett** de Colin M.L. Burnett (GPLv2+).
Puzzles: base pública de Lichess (CC0).

[Código fuente](https://github.com/federicocabrera1978-svg/cabrechess) ·
[CHANGELOG](https://github.com/federicocabrera1978-svg/cabrechess/blob/master/CHANGELOG.md) ·
[Ko-fi](https://ko-fi.com/federicocabrera) ☕
