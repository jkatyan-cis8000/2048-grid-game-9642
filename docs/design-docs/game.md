# Game Module Design

## Overview
The `game.py` module contains the Game class that orchestrates the 2048 game logic, including initialization, move execution, score tracking, and game-over detection.

## Game Class

### Constructor (`__init__()`)
Initializes a new game:
- Creates a Grid instance
- Sets score to 0
- Sets highest_tile to 0
- Calls `_add_initial_tiles()` to place starting tiles

### `_add_initial_tiles()`
Calls `spawn_tile()` from spawner.py twice to place the two initial tiles (both value 2 with 90% probability).

### `_update_highest_tile()`
Scans all tiles in the grid to find and store the highest tile value reached.

### `move(direction)`
Attempts to move tiles in the specified direction:
- direction: "up", "down", "left", or "right"
- Returns True if the move was valid and tiles changed
- Returns False if the move is invalid (no tiles moved)
- On valid move: spawns a new tile and updates highest_tile

### `is_game_over()`
Returns True if no more moves are possible (grid is full and no adjacent matching tiles).

## Integration
- Imports from `grid.py`: Grid class, move functions, can_move
- Imports from `spawner.py`: spawn_tile function (loaded at runtime)
- Designed to be imported by ui.py for game loop integration

## Design Notes
- Game state is stored in self.grid (Grid object), self.score, and self.highest_tile
- Move operations work on the Grid object's tiles attribute
- Tile spawning happens after each valid move to add challenge
