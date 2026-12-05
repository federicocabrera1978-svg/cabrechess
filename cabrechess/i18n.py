# SPDX-License-Identifier: GPL-3.0-or-later
"""Internacionalización (C7): textos de la interfaz en español e inglés.

Uso::

    from cabrechess.i18n import t, set_language
    set_language("en")
    t("menu.play_ai")                      # "Play vs AI"
    t("menu.ai_info", level=3, name="x")   # con formato

Si falta la traducción se usa el español y, si tampoco está, la propia clave.
El idioma se guarda en settings.json ("language": "es" / "en").
"""

DEFAULT_LANGUAGE = "es"
SUPPORTED_LANGUAGES = ["es", "en"]
LANGUAGE_NAMES = {"es": "Español", "en": "English"}

TEXTS = {
    # Ventana
    "app.title": {"es": "CabreChess", "en": "CabreChess"},
    # Menú principal
    "menu.subtitle": {"es": "by Federico Cabrera", "en": "by Federico Cabrera"},
    "menu.play_ai": {"es": "Jugar contra IA", "en": "Play vs AI"},
    "menu.pvp": {"es": "2 Jugadores (PvP)", "en": "2 Players (PvP)"},
    "menu.analysis": {"es": "Análisis", "en": "Analysis"},
    "menu.saved": {"es": "Partidas guardadas", "en": "Saved games"},
    "menu.load_pgn": {"es": "Cargar PGN", "en": "Load PGN"},
    "menu.load_fen": {"es": "Cargar FEN", "en": "Load FEN"},
    "menu.ai_level": {"es": "Nivel IA:", "en": "AI level:"},
    "menu.color": {"es": "Color (vs IA):", "en": "Color (vs AI):"},
    "menu.time": {"es": "Tiempo:", "en": "Time:"},
    "menu.variant": {"es": "Variante:", "en": "Variant:"},
    "menu.engine": {"es": "Rival IA:", "en": "AI opponent:"},
    "menu.settings": {"es": "Ajustes", "en": "Settings"},
    "menu.support": {"es": "Apoyar en Ko-fi", "en": "Support on Ko-fi"},
    "menu.puzzle": {"es": "Puzzle del día", "en": "Daily puzzle"},
    "menu.stats": {"es": "Estadísticas", "en": "Statistics"},
    "menu.ai_info": {"es": "IA nivel {level}: {name}", "en": "AI level {level}: {name}"},
    "menu.stockfish_info": {"es": "Stockfish nivel {level} (Skill Level {skill})",
                            "en": "Stockfish level {level} (Skill Level {skill})"},
    "menu.version": {"es": "v{version} — Motor: Minimax Alpha-Beta",
                     "en": "v{version} — Engine: Minimax Alpha-Beta"},
    "time.increment": {"es": "+{inc} s por jugada", "en": "+{inc} s per move"},
    "time.no_increment": {"es": "sin incremento", "en": "no increment"},
    # Opciones compartidas
    "color.white": {"es": "Blancas", "en": "White"},
    "color.black": {"es": "Negras", "en": "Black"},
    "color.random": {"es": "Azar", "en": "Random"},
    "variant.standard": {"es": "Clásico", "en": "Standard"},
    "variant.chess960": {"es": "Chess960", "en": "Chess960"},
    # Ajustes
    "settings.title": {"es": "Ajustes", "en": "Settings"},
    "settings.subtitle": {"es": "Se guardan solos en settings.json  ·  Esc para volver",
                          "en": "Saved automatically to settings.json  ·  Esc to go back"},
    "settings.board": {"es": "Tablero", "en": "Board"},
    "settings.sound": {"es": "Sonido", "en": "Sound"},
    "settings.sound_on": {"es": "Activado", "en": "On"},
    "settings.sound_off": {"es": "Silenciado", "en": "Muted"},
    "settings.color": {"es": "Color contra la IA", "en": "Color vs AI"},
    "settings.kofi": {"es": "Aviso de Ko-fi", "en": "Ko-fi reminder"},
    "settings.every": {"es": "Cada {n}", "en": "Every {n}"},
    "settings.never": {"es": "Nunca", "en": "Never"},
    "settings.scale": {"es": "Escalado", "en": "Scaling"},
    "settings.scale_smooth": {"es": "Suave", "en": "Smooth"},
    "settings.scale_sharp": {"es": "Nítido (HiDPI)", "en": "Sharp (HiDPI)"},
    "settings.language": {"es": "Idioma", "en": "Language"},
    "settings.engine": {"es": "Rival IA", "en": "AI opponent"},
    "settings.preview": {"es": "Vista previa", "en": "Preview"},
    "settings.back": {"es": "Volver al menú", "en": "Back to menu"},
    # Temas del tablero
    "theme.marron": {"es": "Marrón", "en": "Brown"},
    "theme.azul": {"es": "Azul", "en": "Blue"},
    "theme.verde": {"es": "Verde", "en": "Green"},
    "theme.gris": {"es": "Gris", "en": "Gray"},
    # ── C7 parte 2 ──────────────────────────────────────────────────────────
    # Niveles de la IA (engine.AI_LEVELS)
    "level.1": {"es": "Principiante", "en": "Beginner"},
    "level.2": {"es": "Novato", "en": "Novice"},
    "level.3": {"es": "Aficionado", "en": "Amateur"},
    "level.4": {"es": "Club", "en": "Club"},
    "level.5": {"es": "Fuerte", "en": "Strong"},
    "level.6": {"es": "Experto", "en": "Expert"},
    # Categorías de tiempo (clock.time_category)
    "timecat.bullet": {"es": "Bala", "en": "Bullet"},
    "timecat.blitz": {"es": "Blitz", "en": "Blitz"},
    "timecat.rapid": {"es": "Rápida", "en": "Rapid"},
    "timecat.classical": {"es": "Clásica", "en": "Classical"},
    # Variante
    "variant.position": {"es": "Chess960 · posición {n}", "en": "Chess960 · position {n}"},
    "variant.random": {"es": "Azar", "en": "Random"},
    "variant.pick_title": {"es": "Posición Chess960", "en": "Chess960 position"},
    "variant.pick_prompt": {"es": "Número de posición (0 a 959; la 518 es la clásica):",
                            "en": "Position number (0 to 959; 518 is the classical one):"},
    "variant.pos_invalid": {"es": "La posición tiene que ser un número de 0 a 959",
                            "en": "The position must be a number from 0 to 959"},
    "variant.pos_set": {"es": "Chess960: posición {n}", "en": "Chess960: position {n}"},
    "variant.pos_random": {"es": "Chess960: posición al azar", "en": "Chess960: random position"},
    "variant.menu_info": {"es": "Chess960: posición {n}", "en": "Chess960: position {n}"},
    "variant.menu_info_random": {"es": "Chess960: posición al azar", "en": "Chess960: random position"},
    # Partida
    "game.white_player": {"es": "Jugador Blanco", "en": "White player"},
    "game.black_player": {"es": "Jugador Negro", "en": "Black player"},
    "game.ai_name": {"es": "CabreChess AI", "en": "CabreChess AI"},
    "game.stockfish_level": {"es": "Stockfish (nivel {level})", "en": "Stockfish (level {level})"},
    "game.turn": {"es": "Turno:", "en": "Turn:"},
    "game.moves": {"es": "Movimientos", "en": "Moves"},
    "game.promotion": {"es": "Promoción", "en": "Promotion"},
    "game.mode_pvp": {"es": "PvP", "en": "PvP"},
    "game.mode_vsai": {"es": "vs IA (nivel {level})", "en": "vs AI (level {level})"},
    "game.mode_vssf": {"es": "vs Stockfish (nivel {level})", "en": "vs Stockfish (level {level})"},
    "game.mode_analysis": {"es": "Análisis", "en": "Analysis"},
    "game.thinking_ai": {"es": "IA pensando{dots}", "en": "AI thinking{dots}"},
    "game.thinking_sf": {"es": "Stockfish pensando{dots}", "en": "Stockfish thinking{dots}"},
    "game.move_of": {"es": "Jugada {cur}/{n}  (← → Inicio Fin)", "en": "Move {cur}/{n}  (← → Home End)"},
    "game.result_btn": {"es": "Resultado", "en": "Result"},
    "game.eval": {"es": "Evaluación", "en": "Evaluation"},
    "game.reviewing": {"es": "Buscando errores… {pct}%", "en": "Looking for mistakes… {pct}%"},
    "game.white_colon": {"es": "Blancas:", "en": "White:"},
    "game.black_colon": {"es": "Negras:", "en": "Black:"},
    # Análisis
    "analysis.thinking": {"es": "Analizando…", "en": "Analyzing…"},
    "analysis.no_moves": {"es": "Sin jugadas (partida terminada)", "en": "No moves (game over)"},
    "analysis.best": {"es": "Mejor: {san}   {score}   ({engine}, d{depth})",
                      "en": "Best: {san}   {score}   ({engine}, d{depth})"},
    "analysis.sf_unavailable": {"es": "Stockfish no disponible: {error}", "en": "Stockfish unavailable: {error}"},
    # Fin de partida
    "end.white_wins": {"es": "Ganan las blancas", "en": "White wins"},
    "end.black_wins": {"es": "Ganan las negras", "en": "Black wins"},
    "end.checkmate": {"es": "¡Jaque mate! {g}", "en": "Checkmate! {g}"},
    "end.timeout": {"es": "{g} por tiempo", "en": "{g} on time"},
    "end.timeout_draw": {"es": "Tablas por tiempo", "en": "Draw on time"},
    "end.stalemate": {"es": "Tablas por ahogado", "en": "Draw by stalemate"},
    "end.insufficient": {"es": "Tablas por material insuficiente", "en": "Draw by insufficient material"},
    "end.threefold": {"es": "Tablas por triple repetición", "en": "Draw by threefold repetition"},
    "end.fifty": {"es": "Tablas por la regla de 50 movimientos", "en": "Draw by the 50-move rule"},
    "end.fivefold": {"es": "Tablas por quíntuple repetición", "en": "Draw by fivefold repetition"},
    "end.seventyfive": {"es": "Tablas por la regla de 75 movimientos", "en": "Draw by the 75-move rule"},
    "end.resign": {"es": "{g} por abandono", "en": "{g} by resignation"},
    "end.agreement": {"es": "Tablas por acuerdo", "en": "Draw by agreement"},
    "end.game_over": {"es": "Partida terminada", "en": "Game over"},
    "end.result": {"es": "Resultado: {result}", "en": "Result: {result}"},
    "end.timeout_draw_sub": {"es": "Se acabó el tiempo, pero al rival no le alcanza el material",
                             "en": "Time ran out, but the opponent lacks mating material"},
    "end.save_pgn": {"es": "Guardar PGN", "en": "Save PGN"},
    "end.review": {"es": "Revisar / Analizar", "en": "Review / Analyze"},
    "end.new_game": {"es": "Nueva partida", "en": "New game"},
    "end.close": {"es": "Cerrar", "en": "Close"},
    "end.esc_hint": {"es": "Esc: cerrar y ver el tablero", "en": "Esc: close and see the board"},
    "end.kofi_prompt": {"es": "¿Te gusta CabreChess? Apoyalo en Ko-fi.",
                        "en": "Enjoying CabreChess? Support it on Ko-fi."},
    "end.kofi_yes": {"es": "Apoyar", "en": "Support"},
    "end.kofi_no": {"es": "Ahora no", "en": "Not now"},
    # Diálogos
    "dialog.resign_title": {"es": "¿Abandonar la partida?", "en": "Resign the game?"},
    "dialog.resign_white": {"es": "Las blancas pierden la partida", "en": "White loses the game"},
    "dialog.resign_black": {"es": "Las negras pierden la partida", "en": "Black loses the game"},
    "dialog.resign": {"es": "Abandonar", "en": "Resign"},
    "dialog.cancel": {"es": "Cancelar", "en": "Cancel"},
    "dialog.draw_by_white": {"es": "Las blancas ofrecen tablas", "en": "White offers a draw"},
    "dialog.draw_by_black": {"es": "Las negras ofrecen tablas", "en": "Black offers a draw"},
    "dialog.draw_ask_white": {"es": "¿Aceptan las blancas?", "en": "Does White accept?"},
    "dialog.draw_ask_black": {"es": "¿Aceptan las negras?", "en": "Does Black accept?"},
    "dialog.accept": {"es": "Aceptar", "en": "Accept"},
    "dialog.decline": {"es": "Rechazar", "en": "Decline"},
    "dialog.save_pgn_title": {"es": "Guardar partida PGN", "en": "Save PGN game"},
    "dialog.load_pgn_title": {"es": "Cargar partida PGN", "en": "Load PGN game"},
    "dialog.load_fen_title": {"es": "Cargar FEN", "en": "Load FEN"},
    "dialog.load_fen_prompt": {"es": "Pegá la posición en notación FEN:", "en": "Paste the position in FEN notation:"},
    "dialog.all_files": {"es": "Todos", "en": "All files"},
    # Avisos (toasts)
    "toast.theme": {"es": "Tablero: {name}", "en": "Board: {name}"},
    "toast.kofi_open": {"es": "Abriendo Ko-fi en el navegador. ¡Gracias!",
                        "en": "Opening Ko-fi in your browser. Thanks!"},
    "toast.kofi_copied": {"es": "No se pudo abrir el navegador: link copiado ({url})",
                          "en": "Couldn't open the browser: link copied ({url})"},
    "toast.kofi_url": {"es": "Apoyá en {url}", "en": "Support at {url}"},
    "toast.fen_copied": {"es": "FEN copiado al portapapeles", "en": "FEN copied to clipboard"},
    "toast.pgn_copied": {"es": "PGN copiado al portapapeles", "en": "PGN copied to clipboard"},
    "toast.no_clipboard": {"es": "No se pudo usar el portapapeles", "en": "Couldn't use the clipboard"},
    "toast.no_moves_copy": {"es": "No hay movimientos para copiar.", "en": "No moves to copy."},
    "toast.no_moves_save": {"es": "No hay movimientos para guardar.", "en": "No moves to save."},
    "toast.draw_again": {"es": "Ya ofreciste tablas: mové antes de volver a ofrecer",
                         "en": "You already offered a draw: make a move before offering again"},
    "toast.ai_declines": {"es": "La IA rechaza las tablas", "en": "The AI declines the draw"},
    "toast.draw_declined": {"es": "Tablas rechazadas", "en": "Draw declined"},
    "toast.sf_failed": {"es": "Stockfish no respondió: juega el motor propio",
                        "en": "Stockfish didn't respond: the built-in engine plays"},
    "toast.sf_bad_path": {"es": "Ruta de Stockfish inválida: juega el motor propio",
                          "en": "Invalid Stockfish path: the built-in engine plays"},
    "toast.saved_to": {"es": "Guardado: {path}", "en": "Saved: {path}"},
    "toast.save_failed": {"es": "No se pudo guardar: {error}", "en": "Couldn't save: {error}"},
    "toast.history_failed": {"es": "No se pudo guardar en el historial: {error}",
                             "en": "Couldn't save to the history: {error}"},
    "toast.db_failed": {"es": "No se pudo abrir la base de partidas: {error}",
                        "en": "Couldn't open the games database: {error}"},
    "toast.sound_on": {"es": "Sonido activado", "en": "Sound on"},
    "toast.sound_off": {"es": "Sonido silenciado", "en": "Sound muted"},
    "toast.no_dialog": {"es": "No se pudo abrir el diálogo", "en": "Couldn't open the dialog"},
    "toast.pgn_loaded": {"es": "PGN cargado", "en": "PGN loaded"},
    "toast.pgn_loaded_variant": {"es": "PGN cargado ({variant})", "en": "PGN loaded ({variant})"},
    "toast.fen_loaded": {"es": "FEN cargado", "en": "FEN loaded"},
    "toast.game_not_found": {"es": "No se encontró la partida", "en": "Game not found"},
    "toast.game_deleted": {"es": "Partida borrada", "en": "Game deleted"},
    # Partidas guardadas
    "saved.title": {"es": "Partidas guardadas", "en": "Saved games"},
    "saved.date": {"es": "Fecha", "en": "Date"},
    "saved.mode": {"es": "Modo", "en": "Mode"},
    "saved.result": {"es": "Resultado", "en": "Result"},
    "saved.opening": {"es": "Apertura", "en": "Opening"},
    "saved.empty": {"es": "Todavía no hay partidas. Las partidas terminadas se guardan solas.",
                    "en": "No games yet. Finished games are saved automatically."},
    "saved.range": {"es": "{first}-{last} de {total}  (rueda del mouse / flechas)",
                    "en": "{first}-{last} of {total}  (mouse wheel / arrows)"},
    "saved.open": {"es": "Abrir en análisis", "en": "Open in analysis"},
    "saved.export": {"es": "Exportar PGN", "en": "Export PGN"},
    "saved.delete": {"es": "Borrar", "en": "Delete"},
    "saved.confirm_delete": {"es": "¿Borrar? Click de nuevo", "en": "Delete? Click again"},
    "saved.back": {"es": "Volver", "en": "Back"},
    "saved.mode_pvp": {"es": "2 jugadores", "en": "2 players"},
    "saved.mode_vsai": {"es": "vs IA", "en": "vs AI"},
    "saved.mode_analysis": {"es": "Análisis", "en": "Analysis"},
    # Puzzles
    "puzzle.start": {"es": "Encontrá la mejor jugada", "en": "Find the best move"},
    "puzzle.correct": {"es": "¡Correcto! Seguí…", "en": "Correct! Keep going…"},
    "puzzle.wrong": {"es": "No es la jugada. Probá otra vez", "en": "That's not it. Try again"},
    "puzzle.solved": {"es": "¡Correcto! Puzzle resuelto", "en": "Correct! Puzzle solved"},
    "puzzle.solution": {"es": "Esta era la jugada", "en": "This was the move"},
    "puzzle.hint_text": {"es": "Pista: mové la pieza marcada", "en": "Hint: move the highlighted piece"},
    "puzzle.not_found": {"es": "No se encontraron los puzzles", "en": "Puzzles not found"},
    "puzzle.hint": {"es": "Pista", "en": "Hint"},
    "puzzle.show_solution": {"es": "Ver solución", "en": "Show solution"},
    "puzzle.next": {"es": "Otro puzzle", "en": "Another puzzle"},
    "puzzle.daily": {"es": "Puzzle del día", "en": "Daily puzzle"},
    "puzzle.menu": {"es": "Menú", "en": "Menu"},
    "puzzle.title": {"es": "Puzzle", "en": "Puzzle"},
    "puzzle.to_move_white": {"es": "Juegan Blancas", "en": "White to move"},
    "puzzle.to_move_black": {"es": "Juegan Negras", "en": "Black to move"},
    "puzzle.rating": {"es": "Rating: {rating}", "en": "Rating: {rating}"},
    "puzzle.themes": {"es": "Temas: {themes}", "en": "Themes: {themes}"},
    "puzzle.streak": {"es": "Racha: {current} día(s)  ·  mejor: {best}",
                      "en": "Streak: {current} day(s)  ·  best: {best}"},
    "puzzle.solved_count": {"es": "Resueltos: {solved} de {total}", "en": "Solved: {solved} of {total}"},
    "puzzle.credit": {"es": "Puzzle {id} · base de Lichess (CC0)", "en": "Puzzle {id} · Lichess database (CC0)"},
    "puzzle.keys": {"es": "H pista · S solución · N otro · Esc menú", "en": "H hint · S solution · N next · Esc menu"},
    # Estadísticas
    "stats.win": {"es": "Victoria", "en": "Win"},
    "stats.draw": {"es": "Tablas", "en": "Draw"},
    "stats.loss": {"es": "Derrota", "en": "Loss"},
    "stats.col_level": {"es": "Nivel", "en": "Level"},
    "stats.col_rival": {"es": "Rival", "en": "Opponent"},
    "stats.col_elo": {"es": "Elo IA", "en": "AI Elo"},
    "stats.col_games": {"es": "Partidas", "en": "Games"},
    "stats.col_w": {"es": "V", "en": "W"},
    "stats.col_d": {"es": "E", "en": "D"},
    "stats.col_l": {"es": "D", "en": "L"},
    "stats.col_score": {"es": "Puntaje", "en": "Score"},
    "stats.reset_title": {"es": "¿Reiniciar estadísticas?", "en": "Reset statistics?"},
    "stats.reset_sub_one": {"es": "Se borra 1 partida y el Elo vuelve a {elo}",
                            "en": "1 game will be deleted and the Elo goes back to {elo}"},
    "stats.reset_sub": {"es": "Se borran {n} partidas y el Elo vuelve a {elo}",
                        "en": "{n} games will be deleted and the Elo goes back to {elo}"},
    "stats.reset_all": {"es": "Borrar todo", "en": "Delete all"},
    "stats.nothing": {"es": "No hay estadísticas para borrar", "en": "No statistics to delete"},
    "stats.reset_done": {"es": "Estadísticas reiniciadas", "en": "Statistics reset"},
    "stats.write_failed": {"es": "No se pudo escribir stats.json", "en": "Couldn't write stats.json"},
    "stats.reset_btn": {"es": "Reiniciar estadísticas", "en": "Reset statistics"},
    "stats.back": {"es": "Volver al menú", "en": "Back to menu"},
    "stats.title": {"es": "Estadísticas", "en": "Statistics"},
    "stats.subtitle": {"es": "Partidas contra la IA  ·  se guardan solas en stats.json  ·  Esc para volver",
                       "en": "Games vs the AI  ·  saved automatically to stats.json  ·  Esc to go back"},
    "stats.provisional": {"es": "provisional", "en": "provisional"},
    "stats.peak": {"es": "máximo {elo}", "en": "peak {elo}"},
    "stats.games": {"es": "Partidas", "en": "Games"},
    "stats.wins": {"es": "Victorias", "en": "Wins"},
    "stats.draws": {"es": "Empates", "en": "Draws"},
    "stats.losses": {"es": "Derrotas", "en": "Losses"},
    "stats.score": {"es": "Puntaje", "en": "Score"},
    "stats.elo": {"es": "Elo estimado", "en": "Estimated Elo"},
    "stats.sf_all": {"es": "Stockfish (todos)", "en": "Stockfish (all)"},
    "stats.c960_incl": {"es": "Chess960 (incluidas)", "en": "Chess960 (included)"},
    "stats.by_level": {"es": "Por nivel de IA", "en": "By AI level"},
    "stats.note1": {"es": "Elo estimado: fórmula Elo estándar con K = {k}, empezando en {start},",
                    "en": "Estimated Elo: standard Elo formula with K = {k}, starting at {start},"},
    "stats.note2": {"es": "contra el Elo asignado a cada nivel. Provisional con menos de {n} partidas.",
                    "en": "against the Elo assigned to each level. Provisional with fewer than {n} games."},
    "stats.recent": {"es": "Últimas partidas", "en": "Recent games"},
    "stats.empty1": {"es": "Todavía no hay partidas.", "en": "No games yet."},
    "stats.empty2": {"es": "Jugá contra la IA y aparecen acá.", "en": "Play against the AI and they show up here."},
    "stats.rival_sf": {"es": "Stockfish nivel {level}", "en": "Stockfish level {level}"},
    "stats.rival_ai": {"es": "IA nivel {level}", "en": "AI level {level}"},
    "stats.with_white": {"es": "con blancas", "en": "as White"},
    "stats.with_black": {"es": "con negras", "en": "as Black"},
    # Revisión
    "review.?!": {"es": "Imprecisiones", "en": "Inaccuracies"},
    "review.?": {"es": "Errores", "en": "Mistakes"},
    "review.??": {"es": "Errores graves", "en": "Blunders"},
}

# Temas de los puzzles de Lichess (puzzles.THEME_NAMES tiene el español).
THEME_NAMES_EN = {
    "mate": "mate", "mateIn1": "mate in 1", "mateIn2": "mate in 2", "mateIn3": "mate in 3",
    "backRankMate": "back rank mate", "fork": "fork", "pin": "pin", "skewer": "skewer",
    "discoveredAttack": "discovered attack", "hangingPiece": "hanging piece",
    "sacrifice": "sacrifice", "deflection": "deflection", "attraction": "attraction",
    "trappedPiece": "trapped piece", "promotion": "promotion", "endgame": "endgame",
    "middlegame": "middlegame", "opening": "opening", "advancedPawn": "advanced pawn",
    "crushing": "crushing", "advantage": "advantage", "short": "short", "long": "long",
    "veryLong": "very long", "oneMove": "one move", "kingsideAttack": "kingside attack",
    "queensideAttack": "queenside attack", "defensiveMove": "defensive move",
    "quietMove": "quiet move", "exposedKing": "exposed king", "intermezzo": "intermezzo",
    "doubleCheck": "double check", "clearance": "clearance", "interference": "interference",
    "xRayAttack": "X-ray attack", "zugzwang": "zugzwang", "capturingDefender": "capture the defender",
    "rookEndgame": "rook endgame", "queenEndgame": "queen endgame", "pawnEndgame": "pawn endgame",
    "bishopEndgame": "bishop endgame", "knightEndgame": "knight endgame",
    "queenRookEndgame": "queen and rook endgame",
}

# Aperturas: nombre en castellano (openings.OPENINGS) -> nombre en inglés.
OPENING_NAMES_EN = {
    "Apertura del peón de rey": "King's Pawn Opening",
    "Partida abierta": "Open Game",
    "Gambito del centro": "Center Game",
    "Apertura del alfil": "Bishop's Opening",
    "Apertura Vienesa": "Vienna Game",
    "Gambito de rey": "King's Gambit",
    "Gambito de rey aceptado": "King's Gambit Accepted",
    "Apertura del caballo de rey": "King's Knight Opening",
    "Gambito Letón": "Latvian Gambit",
    "Defensa Philidor": "Philidor Defense",
    "Defensa Petrov": "Petrov's Defense",
    "Apertura Escocesa": "Scotch Game",
    "Apertura de los tres caballos": "Three Knights Opening",
    "Apertura de los cuatro caballos": "Four Knights Game",
    "Apertura Italiana": "Italian Game",
    "Apertura Italiana: Giuoco Piano": "Italian Game: Giuoco Piano",
    "Gambito Evans": "Evans Gambit",
    "Apertura Italiana: Giuoco Piano, 4.c3": "Italian Game: Giuoco Piano, 4.c3",
    "Defensa de los dos caballos": "Two Knights Defense",
    "Defensa de los dos caballos: 4.Cg5": "Two Knights Defense: 4.Ng5",
    "Apertura Española (Ruy López)": "Ruy Lopez",
    "Apertura Española: Gambito Schliemann": "Ruy Lopez: Schliemann Gambit",
    "Apertura Española: Defensa Berlinesa": "Ruy Lopez: Berlin Defense",
    "Apertura Española: Variante del cambio": "Ruy Lopez: Exchange Variation",
    "Apertura Española: Defensa Morphy": "Ruy Lopez: Morphy Defense",
    "Defensa Escandinava": "Scandinavian Defense",
    "Defensa Alekhine": "Alekhine's Defense",
    "Defensa Moderna": "Modern Defense",
    "Defensa Pirc": "Pirc Defense",
    "Defensa Caro-Kann": "Caro-Kann Defense",
    "Defensa Caro-Kann: Variante del avance": "Caro-Kann Defense: Advance Variation",
    "Defensa Caro-Kann: Variante del cambio": "Caro-Kann Defense: Exchange Variation",
    "Defensa Caro-Kann: Variante clásica": "Caro-Kann Defense: Classical Variation",
    "Defensa Siciliana": "Sicilian Defense",
    "Defensa Siciliana: Gambito Smith-Morra": "Sicilian Defense: Smith-Morra Gambit",
    "Defensa Siciliana: Variante Alapin": "Sicilian Defense: Alapin Variation",
    "Defensa Siciliana: Variante cerrada": "Sicilian Defense: Closed Variation",
    "Defensa Siciliana: Variante Sveshnikov": "Sicilian Defense: Sveshnikov Variation",
    "Defensa Siciliana: Variante del Dragón": "Sicilian Defense: Dragon Variation",
    "Defensa Siciliana: Variante Najdorf": "Sicilian Defense: Najdorf Variation",
    "Defensa Francesa": "French Defense",
    "Defensa Francesa: Variante del cambio": "French Defense: Exchange Variation",
    "Defensa Francesa: Variante del avance": "French Defense: Advance Variation",
    "Defensa Francesa: Variante Tarrasch": "French Defense: Tarrasch Variation",
    "Defensa Francesa: Variante clásica": "French Defense: Classical Variation",
    "Defensa Francesa: Variante Winawer": "French Defense: Winawer Variation",
    "Apertura del peón de dama": "Queen's Pawn Opening",
    "Sistema Londres": "London System",
    "Gambito de dama": "Queen's Gambit",
    "Gambito de dama: Defensa Chigorin": "Queen's Gambit: Chigorin Defense",
    "Gambito de dama: Contragambito Albin": "Queen's Gambit: Albin Countergambit",
    "Defensa Eslava": "Slav Defense",
    "Gambito de dama aceptado": "Queen's Gambit Accepted",
    "Gambito de dama rehusado": "Queen's Gambit Declined",
    "Defensa Semieslava": "Semi-Slav Defense",
    "Defensa India": "Indian Defense",
    "Defensa Benoni": "Benoni Defense",
    "Gambito Benko": "Benko Gambit",
    "Defensa Benoni Moderna": "Modern Benoni",
    "Defensa Grünfeld": "Grünfeld Defense",
    "Apertura Catalana": "Catalan Opening",
    "Defensa Bogo-India": "Bogo-Indian Defense",
    "Defensa India de dama": "Queen's Indian Defense",
    "Defensa Nimzo-India": "Nimzo-Indian Defense",
    "Defensa India de rey": "King's Indian Defense",
    "Defensa Holandesa": "Dutch Defense",
    "Apertura Polaca": "Polish Opening",
    "Apertura Larsen": "Nimzo-Larsen Attack",
    "Apertura Bird": "Bird's Opening",
    "Apertura Réti": "Réti Opening",
    "Apertura Inglesa": "English Opening",
    "Apertura Inglesa: Siciliana invertida": "English Opening: Reversed Sicilian",
    "Apertura Inglesa: Variante simétrica": "English Opening: Symmetrical Variation",
}

_current = DEFAULT_LANGUAGE


def normalize_language(lang):
    """Devuelve un idioma soportado ("es" si no se reconoce)."""
    if isinstance(lang, str):
        lang = lang.strip().lower()[:2]
        if lang in SUPPORTED_LANGUAGES:
            return lang
    return DEFAULT_LANGUAGE


def set_language(lang):
    """Cambia el idioma activo. Devuelve el idioma que quedó."""
    global _current
    _current = normalize_language(lang)
    return _current


def get_language():
    return _current


def t(key, lang=None, **fmt):
    """Texto de ``key`` en el idioma activo (o ``lang``). Si falta, usa el
    español y, si tampoco está, la clave. ``fmt`` se aplica con str.format."""
    entry = TEXTS.get(key)
    if entry is None:
        text = key
    else:
        text = entry.get(lang or _current) or entry.get(DEFAULT_LANGUAGE) or key
    if fmt:
        try:
            text = text.format(**fmt)
        except (KeyError, IndexError, ValueError):
            pass
    return text


def level_name(level):
    """Nombre del nivel de la IA (1-6) en el idioma activo."""
    key = f"level.{level}"
    return t(key) if key in TEXTS else t("level.3")


def theme_name(key, spanish=None):
    """Tema de un puzzle de Lichess (``fork`` -> "ataque doble" / "fork")."""
    if _current == "en":
        return THEME_NAMES_EN.get(key, key)
    return spanish if spanish is not None else key


def opening_name(spanish):
    """Nombre de una apertura en el idioma activo (en el PGN queda en castellano)."""
    if _current == "en":
        return OPENING_NAMES_EN.get(spanish, spanish)
    return spanish
