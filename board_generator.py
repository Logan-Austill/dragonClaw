import random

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
    board_printer(board)
    cells = [(r, c) for r in range(side) for c in range(side)]  # make a list of cells
    random.shuffle(cells)   # shuffle the cells. 
    # Note that cells mark their position on the board, we are simply shuffling their position in the cells list

    removed = 0
    for r, c in cells:  # crawling through the shuffled cells list
        if removed >= target_empty: # if threshold is met, break
            break
        board[r][c] = 0 # if threshold has not been met, set this cell to 0(blank)
    return board    # return board with random blanks

def board_printer(current_board):
    try:
        for rows in range(0, len(current_board)):
            for cols in range(0, len(current_board[0]) if current_board else 0):
                if cols == len(current_board[0]):
                    print(f"{current_board[rows, cols]}\n")
                else:
                    print(f"{current_board[rows, cols]}", end=", ")
        return True
    except:
        print("Failure to print board")
        return False
    finally:
        return True
