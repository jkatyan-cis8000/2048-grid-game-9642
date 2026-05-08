# Spawner Module Design

## Overview
The spawner module handles random tile spawning after valid moves in the 2048 game.

## Implementation Details

### `spawn_tile(grid)`
- **Purpose**: Adds a new tile (2 or 4) to a random empty cell
- **Algorithm**:
  1. Scans the grid to find all empty cells (value = 0)
  2. Returns early if no empty cells exist
  3. Selects a random empty cell
  4. Assigns value 2 (90% probability) or 4 (10% probability)
  5. Returns the modified grid

### Probability Distribution
- Value 2: 90% chance (standard 2048 behavior)
- Value 4: 10% chance (rare spawn)

### Constraints
- Only spawns when empty cells exist
- Preserves existing tile positions
- Pure random selection (no weighted bias beyond value probabilities)

## Dependencies
- **Grid class**: Requires access to `grid.tiles` 2D array
- **Random module**: Standard library only
