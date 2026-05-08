# Grid Movement and Merging Logic Design

## Overview

This module implements the core 2048 game mechanics: sliding tiles in four directions and merging adjacent tiles with the same value.

## Grid Class

The `Grid` class manages a 4x4 board represented as a list of lists. It provides:
- Constructor with configurable size (default 4)
- `get_grid()` method to access the internal 2D array

## Movement Functions

All movement functions return a tuple of `(new_grid, moved)` where:
- `new_grid` is the resulting grid after the move
- `moved` is a boolean indicating if the grid changed

### move_left(grid)
Slides all tiles to the left, merging adjacent equal tiles. For each row:
1. Remove zeros (empty cells)
2. Merge adjacent equal tiles from left to right
3. Pad with zeros on the right

### move_right(grid)
Slides all tiles to the right:
1. Reverse each row
2. Apply slide-and-merge logic
3. Reverse the result

### move_up(grid)
Slides all tiles up:
1. Extract each column
2. Apply slide-and-merge logic
3. Reconstruct the grid

### move_down(grid)
Slides all tiles down:
1. Extract each column
2. Reverse the column
3. Apply slide-and-merge logic
4. Reverse the result and reconstruct

## Merge Logic (_slide_and_merge)

The key algorithm handles the non-trivial merging behavior:

1. **Extract non-zero values** from the row
2. **Merge adjacent equals** from left to right:
   - Compare each tile with the next
   - If equal, merge them (double the value) and skip the next tile
   - This ensures each tile only merges once per move
3. **Pad with zeros** to restore original length

### Example: [2,2,2,2] → [4,4]
- Non-zero: [2,2,2,2]
- Process index 0: 2 == 2, merge to 4, skip index 1
- Process index 2: 2 == 2, merge to 4, skip index 3
- Result: [4,4]

### Example: [2,2,4,4] → [4,8]
- Non-zero: [2,2,4,4]
- Process index 0: 2 == 2, merge to 4, skip index 1
- Process index 2: 4 == 4, merge to 8, skip index 3
- Result: [4,8]

## Utility Functions

### get_empty_cells(grid)
Returns a list of (row, col) tuples for all cells with value 0.

### can_move(grid)
Returns True if any move is possible:
1. If there are empty cells, moves are possible
2. Otherwise, check if any adjacent tiles (horizontally or vertically) have the same value
