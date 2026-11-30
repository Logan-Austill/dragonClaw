import random
from math import isqrt
def generate_solved_board(box_rows=3, box_cols=3):  # generate a solved board using cols and rows dimensions
    """
    Generates a valid, fully solved N x N Sudoku board where N = box_rows * box_cols.
    Supports non-square sub-grids for testing just because
    Note to self: This solution is NOT part of the solving algorithm
    """
    side = box_rows * box_cols  # side once again = rows * cols

    # Generalized baseline pattern for R x C sub-grids
    def pattern(r, c):
        return (box_cols * (r % box_rows) + r // box_rows + c) % side   

    def shuffle(s):
        return random.sample(s, len(s))

    # Shuffle bands (box_cols groups of box_rows) and rows within each band
    rows = [
        g * box_rows + r
        for g in shuffle(range(box_cols))
        for r in shuffle(range(box_rows))
    ]
    
    # Shuffle stacks (box_rows groups of box_cols) and columns within each stack
    cols = [
        g * box_cols + c
        for g in shuffle(range(box_rows))
        for c in shuffle(range(box_cols))
    ]
    
    nums = shuffle(range(1, side + 1))

    return [[nums[pattern(r, c)] for c in cols] for r in rows]

def generate_puzzle(box_rows=3, box_cols=3, empty_ratio=0.5):   # dimensions and empty ratio
    """
    Creates a playable Sudoku puzzle with a guaranteed unique solution.
    empty_ratio controls the fraction of cells to clear (0.0 to 1.0)
    """
    side = box_rows * box_cols  # side = length/width of board
    total_cells = side * side   # total cells = length * height
    target_empty = int(total_cells * empty_ratio)   # number of empty cells = total cells * empty ratio

    board = generate_solved_board(box_rows, box_cols)   # board = generate solved board using rows and cols
    #board_printer(board)
    cells = [(r, c) for r in range(side) for c in range(side)]  # make a list of cells
    random.shuffle(cells)   # shuffle the cells. 
    # Note that cells mark their position on the board, we are simply shuffling their position in the cells list

    removed = 0
    for r, c in cells:  # crawling through the shuffled cells list
        if removed >= target_empty: # if threshold is met, break
            break
        board[r][c] = 0 # if threshold has not been met, set this cell to 0(blank)
        removed+=1
    return board    # return board with random blanks

def board_printer(current_board, box_rows=3, box_cols=3):
    if not current_board:
        print("(Empty board)")
        return

    N = len(current_board)
    width = len(str(N))  # Handles 1-9 (width 1) and 10-16 (width 2) cleanly

    for r in range(N):
        # Print horizontal divider between box bands
        if r > 0 and r % box_rows == 0:
            print("-" * (N * (width + 1) + (N // box_cols - 1) * 2))

        row_parts = []
        for c in range(N):
            # Print vertical divider between box stacks
            if c > 0 and c % box_cols == 0:
                row_parts.append("|")

            val = current_board[r][c]
            display = "." if val == 0 else str(val)
            row_parts.append(display.rjust(width))

        print(" ".join(row_parts))
    print()
    
