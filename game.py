from grid import Grid, move_left, move_right, move_up, move_down, can_move, get_empty_cells


class Game:
    def __init__(self):
        self.grid = Grid()
        self.score = 0
        self.highest_tile = 0
        self._add_initial_tiles()

    def _add_initial_tiles(self):
        from spawner import spawn_tile
        spawn_tile(self.grid)
        spawn_tile(self.grid)
        self._update_highest_tile()

    def _update_highest_tile(self):
        for row in self.grid.tiles:
            for tile in row:
                if tile > self.highest_tile:
                    self.highest_tile = tile

    def move(self, direction):
        if direction == "left":
            new_grid, moved = move_left(self.grid)
        elif direction == "right":
            new_grid, moved = move_right(self.grid)
        elif direction == "up":
            new_grid, moved = move_up(self.grid)
        elif direction == "down":
            new_grid, moved = move_down(self.grid)
        else:
            return False
        
        if not moved:
            return False
        
        old_grid = self.grid
        self.grid = new_grid
        
        for row in range(4):
            for col in range(4):
                old_val = old_grid.tiles[row][col]
                new_val = self.grid.tiles[row][col]
                if new_val > old_val:
                    self.score += new_val - old_val
        
        from spawner import spawn_tile
        spawn_tile(self.grid)
        self._update_highest_tile()
        
        return True

    def is_game_over(self):
        return not can_move(self.grid)

    def get_score(self):
        return self.score

    def get_highest_tile(self):
        return self.highest_tile
