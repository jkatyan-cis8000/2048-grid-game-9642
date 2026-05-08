import random
from grid import Grid


def spawn_tile(grid):
    """Add a new tile (2 or 4) to a random empty cell."""
    empty_cells = []
    for row in range(4):
        for col in range(4):
            if grid.tiles[row][col] == 0:
                empty_cells.append((row, col))
    
    if not empty_cells:
        return grid
    
    row, col = random.choice(empty_cells)
    value = 4 if random.random() < 0.1 else 2
    grid.tiles[row][col] = value
    return grid