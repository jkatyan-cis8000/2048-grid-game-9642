# UI Module Design

## Overview
The `ui.py` module handles all user interaction and visual feedback for the 2048 game. It uses Python's built-in `curses` library for terminal-based display and input handling.

## Functions

### `display_grid(stdscr, grid)`
Displays the 4x4 grid with tile values in a bordered format using ASCII characters.
- Draws a header with "2048 Game"
- Renders each cell with vertical bars for clear separation
- Empty cells (value 0) display as blank spaces
- Tile values are centered in their cells

### `display_score(stdscr, score)`
Shows the current score at line 8 of the terminal display.

### `display_highest_tile(stdscr, tile)`
Shows the highest tile value reached so far at line 9.

### `get_direction_input(stdscr)`
Reads keyboard input and translates arrow keys to movement directions:
- `KEY_UP` → "up"
- `KEY_DOWN` → "down"
- `KEY_LEFT` → "left"
- `KEY_RIGHT` → "right"
- 'q' or 'Q' → "quit"
- Returns `None` for other keys

### `display_game_over(stdscr, score, highest_tile)`
Displays the final game state when the game ends:
- Game Over message
- Final score
- Highest tile achieved
- Quit instruction

### `run_game()`
Main game loop that:
1. Initializes a Game instance
2. Enters a loop: display state → get input → play move → check game over
3. Shows game over screen when the game ends
4. Exits when user presses 'q'

## Integration
- Imports from `game.py` for Game class
- Uses `curses.wrapper()` for safe terminal handling
- No external dependencies beyond Python standard library
