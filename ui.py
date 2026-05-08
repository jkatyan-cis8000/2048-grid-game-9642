import curses
from game import Game


def display_grid(stdscr, grid):
    """Display the 4x4 grid with tile values."""
    stdscr.addstr(0, 0, "2048 Game")
    stdscr.addstr(1, 0, "=" * 25)
    
    for row in range(4):
        stdscr.addstr(row + 2, 0, "+------+------+------+------+")
        line = ""
        for col in range(4):
            value = grid.tiles[row][col]
            if value == 0:
                line += "|      "
            else:
                line += f"|{value:^6}"
        stdscr.addstr(row + 3, 0, line + "|")
    
    stdscr.addstr(6, 0, "+------+------+------+------+")


def display_score(stdscr, score):
    """Display the current score."""
    stdscr.addstr(8, 0, f"Score: {score}")


def display_highest_tile(stdscr, tile):
    """Display the highest tile reached."""
    stdscr.addstr(9, 0, f"Highest Tile: {tile}")


def get_direction_input(stdscr):
    """Read arrow key input from user."""
    stdscr.echo()
    key = stdscr.getch()
    
    if key == curses.KEY_UP:
        return "up"
    elif key == curses.KEY_DOWN:
        return "down"
    elif key == curses.KEY_LEFT:
        return "left"
    elif key == curses.KEY_RIGHT:
        return "right"
    elif key in (ord('q'), ord('Q')):
        return "quit"
    
    return None


def display_game_over(stdscr, score, highest_tile):
    """Display game over message."""
    stdscr.addstr(11, 0, "Game Over!")
    stdscr.addstr(12, 0, f"Final Score: {score}")
    stdscr.addstr(13, 0, f"Highest Tile: {highest_tile}")
    stdscr.addstr(14, 0, "Press 'q' to quit")


def run_game():
    """Main game loop that ties everything together."""
    def game_loop(stdscr):
        game = Game()
        
        while True:
            stdscr.clear()
            display_grid(stdscr, game.grid)
            display_score(stdscr, game.score)
            display_highest_tile(stdscr, game.highest_tile)
            stdscr.addstr(10, 0, "Use arrow keys to move. Press 'q' to quit.")
            stdscr.refresh()
            
            if game.is_game_over():
                display_game_over(stdscr, game.score, game.highest_tile)
                stdscr.refresh()
                while True:
                    key = stdscr.getch()
                    if key in (ord('q'), ord('Q')):
                        return
            
            direction = get_direction_input(stdscr)
            
            if direction == "quit":
                return
            
            if direction:
                game.move(direction)
    
    curses.wrapper(game_loop)


if __name__ == "__main__":
    run_game()
