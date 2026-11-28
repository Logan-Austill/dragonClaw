
from board import validate_board, candidates, consistent

def solve_backtracking(board, feasibility_check=None, mrv_selection=None, stats=None):
    """
    Base backtracking algorithm to work from
    """
    validate_board(board)   # checking board dimensions and that cell values are valid

    # Used for tracking metrics
    if stats is None:
        stats = {}

    # tracks nodes expanded, nodes pruned and assignments tried
    stats["nodes_expanded"] = 0
    stats["nodes_pruned"] = 0
    stats["assignments_tried"] = 0

    # Checking for duplicate values in invalid places
    if not consistent(board):
        return None

    # Creating the grid used for backtracking
    grid = [list(row) for row in board] # make a list of rows for each row in the board

    def select_unassigned_variable():
        best_cell = None
        best_candidates = None
        min_count = len(grid) + 1

        for r in range(len(grid)):
            for c in range(len(grid)):
                if grid[r][c] == 0:
                    cands = candidates(grid, r, c)
                    count = len(cands)
                        
                    if count == 0:
                        return (r, c), set()
                        
                    if count < min_count:
                        min_count = count
                        best_cell = (r, c)
                        best_candidates = cands
                            
                        if min_count == 1:
                            return best_cell, best_candidates
        return best_cell, best_candidates

    def search():
        stats["nodes_expanded"] += 1    # each search is a node expanded

        if not stats["nodes_expanded"] % 10000:
            print(f"{stats["nodes_expanded"]}")

        if mrv_selection:
            select_unassigned_variable()
        else:
            # Keeps track of empty cells
            empty = None

            for r in range(len(grid)):  # for each row in grid
                for c in range(len(grid)):  # for each col in grid
                    if grid[r][c] == 0: # if value at [r][c] = 0
                        empty = (r, c)  # empty = a tuple(r, c)
                        break
                if empty is not None:   # if empty is something
                    break

        empty, cell_candidates = select_unassigned_variable()

        if empty is None:   # if empty is None
            return True

        r, c = empty    # r, c both are whatever empty is

        # Tries each candidate value (available values) in empty grid positions
        for value in sorted(candidates(grid, r, c)):    # let's try a value
            stats["assignments_tried"] += 1 # now we've tried to place a value
            grid[r][c] = value  # grid[r][c] = value, duh

            allowed = True  # set allowed = True

            if feasibility_check:   # if we want to use LP-Relaxation
                state = tuple(tuple(row) for row in grid)   # state = a tuple of tuples which each are a row in the grid
                allowed = feasibility_check(state)  # allowed = whatever this state returns after checking

            if not allowed: # if no solution, prune it and increment prune count
                stats["nodes_pruned"] += 1

            if allowed and search():    # if solution and empty is None (see line #40)
                return True

            grid[r][c] = 0  # grid[r][c] = 0 if failure to find solution

        return False

    # If successful, return the grid
    if search():
        return tuple(tuple(row) for row in grid)

    return None
