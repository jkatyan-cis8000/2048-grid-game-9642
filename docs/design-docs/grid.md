# Grid Module Design

## Overview
The grid module manages the 4x4 game board and handles all tile movement mechanics.

## Components

### Grid Class
- **Purpose**: Stores and manages the 4x4 board state
- **Attributes**:
  - `tiles`: 2D list of integers representing the board (0 = empty)
- **Methods**:
  - `__init__(tiles=None)`: Initialize grid, creates empty 4x4 if no tiles provided
  - `copy()`: Returns a deep copy of the grid

### Movement Functions

All movement functions follow the same pattern:
- **Input**: Grid object
- **Output**: Tuple of (new_grid, moved)
- **moved**: Boolean indicating if the grid state changed

#### `move_left(grid)`
1. For each row:
   - Extract non-zero tiles
   - Merge adjacent equal tiles (double value, only once per tile)
   - Pad with zeros on the right
2. Returns modified grid and whether any change occurred

#### `move_right(grid)`
1. For each row:
   - Extract non-zero tiles
   - Merge from right to left (avoid double-merge)
   - Pad with zeros on the left
2. Returns modified grid and whether any change occurred

#### `move_up(grid)`
1. For each column:
   - Extract non-zero tiles from top to bottom
   - Merge adjacent equal tiles
   - Pad with zeros at bottom
2. Returns modified grid and whether any change occurred

#### `move_down(grid)`
1. For each column:
   - Extract non-zero tiles from bottom to top
   - Merge adjacent equal tiles
   - Pad with zeros at top
2. Returns modified grid and whether any change occurred

### Utility Functions

#### `can_move(grid)`
- Checks if any valid moves are possible
- Returns `True` if:
  - Any empty cell exists, OR
  - Any adjacent pair has equal values
- Returns `False` if grid is full and no merges possible

#### `get_empty_cells(grid)`
- Returns list of (row, col) tuples for all empty cells
- Used by spawner to find valid spawn positions

## Merge Logic
The merge algorithm processes tiles sequentially:
- `[2, 2, 2, 2]` → `[4, 4]` (not `[4, 0, 4]`)
- Each tile can only merge once per move
- Merged tiles don't participate in further merges

## Dependencies
- Pure Python, no external dependencies
- Used by: spawner, game modules
