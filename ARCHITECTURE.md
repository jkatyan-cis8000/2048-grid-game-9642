# 2048 Game Architecture

## Overview
A standard 4x4 grid game where players slide tiles to combine matching values.

## Modules

### 1. grid.py
**Responsibility**: Core grid management and movement mechanics

**Exports**:
- `Grid` class - manages the 4x4 board state
- `move_left(grid)` - slides and merges tiles to the left
- `move_right(grid)` - slides and merges tiles to the right
- `move_up(grid)` - slides and merges tiles upward
- `move_down(grid)` - slides and merges tiles downward
- `can_move(grid)` - checks if any moves are possible

**Interfaces**:
- Grid stores tiles as a 2D list of integers
- Move functions return (new_grid, moved) tuple
- Moved indicates if the grid state changed

### 2. spawner.py
**Responsibility**: Random tile spawning

**Exports**:
- `spawn_tile(grid)` - adds a 2 or 4 to a random empty cell

**Interfaces**:
- Takes Grid object as input
- Returns modified Grid with one new tile
- Only spawns if empty cells exist

### 3. game.py
**Responsibility**: Main game loop and state management

**Exports**:
- `Game` class - orchestrates the game
- `start()` - initialize game with two tiles
- `play_move(direction)` - process a player move
- `get_score()` - return current score
- `get_highest_tile()` - return highest tile value
- `is_game_over()` - check if game ended

**Interfaces**:
- Depends on Grid, Spawner modules
- Coordinates scoring and game-over detection

### 4. ui.py
**Responsibility**: User interface and input handling

**Exports**:
- `display_grid(grid)` - shows the grid state
- `display_score(score)` - shows current score
- `display_highest_tile(tile)` - shows highest tile
- `get_direction_input()` - reads arrow keys
- `display_game_over(score, highest_tile)` - shows end game message

**Interfaces**:
- Depends on Game module for state
- Uses standard input/output

## Data Flow
```
User Input → UI → Game → Grid + Spawner → UI
```

## File Map
- `game.py` - Main game orchestration (team member 1)
- `grid.py` - Grid and movement logic (team member 2)
- `spawner.py` - Random tile spawning (team member 2)
- `ui.py` - Input and display (team member 1 or 3)
- `main.py` - Entry point (included in game.py or ui.py)
