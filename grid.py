class Grid:
    def __init__(self, tiles=None):
        if tiles is None:
            self.tiles = [[0] * 4 for _ in range(4)]
        else:
            self.tiles = tiles
    
    def copy(self):
        new_tiles = [row[:] for row in self.tiles]
        return Grid(new_tiles)


def move_left(grid):
    """Slide and merge tiles to the left."""
    new_grid = grid.copy()
    moved = False
    
    for row in range(4):
        tiles = [t for t in new_grid.tiles[row] if t != 0]
        merged = []
        i = 0
        while i < len(tiles):
            if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
                merged.append(tiles[i] * 2)
                i += 2
            else:
                merged.append(tiles[i])
                i += 1
        merged.extend([0] * (4 - len(merged)))
        
        if new_grid.tiles[row] != merged:
            moved = True
        new_grid.tiles[row] = merged
    
    return new_grid, moved


def move_right(grid):
    """Slide and merge tiles to the right."""
    new_grid = grid.copy()
    moved = False
    
    for row in range(4):
        tiles = [t for t in new_grid.tiles[row] if t != 0]
        merged = []
        i = len(tiles) - 1
        while i >= 0:
            if i > 0 and tiles[i] == tiles[i - 1]:
                merged.insert(0, tiles[i] * 2)
                i -= 2
            else:
                merged.insert(0, tiles[i])
                i -= 1
        merged = [0] * (4 - len(merged)) + merged
        
        if new_grid.tiles[row] != merged:
            moved = True
        new_grid.tiles[row] = merged
    
    return new_grid, moved


def move_up(grid):
    """Slide and merge tiles upward."""
    new_grid = grid.copy()
    moved = False
    
    for col in range(4):
        tiles = [new_grid.tiles[row][col] for row in range(4) if new_grid.tiles[row][col] != 0]
        merged = []
        i = 0
        while i < len(tiles):
            if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
                merged.append(tiles[i] * 2)
                i += 2
            else:
                merged.append(tiles[i])
                i += 1
        merged.extend([0] * (4 - len(merged)))
        
        for row in range(4):
            if new_grid.tiles[row][col] != merged[row]:
                moved = True
            new_grid.tiles[row][col] = merged[row]
    
    return new_grid, moved


def move_down(grid):
    """Slide and merge tiles downward."""
    new_grid = grid.copy()
    moved = False
    
    for col in range(4):
        tiles = [new_grid.tiles[row][col] for row in range(4) if new_grid.tiles[row][col] != 0]
        merged = []
        i = len(tiles) - 1
        while i >= 0:
            if i > 0 and tiles[i] == tiles[i - 1]:
                merged.insert(0, tiles[i] * 2)
                i -= 2
            else:
                merged.insert(0, tiles[i])
                i -= 1
        merged = [0] * (4 - len(merged)) + merged
    
        for row in range(4):
            if new_grid.tiles[row][col] != merged[row]:
                moved = True
            new_grid.tiles[row][col] = merged[row]
    
    return new_grid, moved


def can_move(grid):
    """Check if any moves are possible."""
    for row in range(4):
        for col in range(4):
            if grid.tiles[row][col] == 0:
                return True
            if col < 3 and grid.tiles[row][col] == grid.tiles[row][col + 1]:
                return True
            if row < 3 and grid.tiles[row][col] == grid.tiles[row + 1][col]:
                return True
    return False


def get_empty_cells(grid):
    """Return a list of empty cell coordinates."""
    empty_cells = []
    for row in range(4):
        for col in range(4):
            if grid.tiles[row][col] == 0:
                empty_cells.append((row, col))
    return empty_cells