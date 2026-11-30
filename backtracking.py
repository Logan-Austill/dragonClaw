
from board import validate_board, candidates, consistent

def solve_backtracking(board, mrv_selection=None, stats=None):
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
        """
        Uses the MRV heuristic to get the next unassigned cell. 
        The goal is the choose the cell with fewest valid candidates values remaining, so the
        potential deadends can be detected early and reduce the search space branching factor.
        """
        #initialize tracking variables for best cell the we know of
        best_cell = None
        best_candidates = None
        # initalize min count to highest possible value tham any number of candidates on grid to
        # make sure it will update the min to first valid empty cell.
        min_count = len(grid) + 1
        # go through the row index of the grid
        for r in range(len(grid)):
            # go through the column of the grid
            for c in range(len(grid)):
                # Check if this is the empty cell
                if grid[r][c] == 0:

                    #calls the candidates that can be placed in the cell
                    cands = candidates(grid, r, c)
                    # stores the number of candidates for this cell.
                    count = len(cands)
                    # if there is zero valid candidates for the cell then there is a deadend
                    #retrun the cell coordinates and an the empty set triggers backtracking immediately.
                    if count == 0:
                        return (r, c), set()
                    # if the cell has fewer valiad candidates than the previos cells, this is a constraint cell
                    # and we update best candidates.
                    if count < min_count:
                        min_count = count
                        best_cell = (r, c)
                        best_candidates = cands
                         # this would be the most constraint possible cell and 
                         # we stop searching and return if there is only one candidates.   
                        if min_count == 1:
                            return best_cell, best_candidates
        return best_cell, best_candidates

    def search():
        stats["nodes_expanded"] += 1    # each search is a node expanded

        if not stats["nodes_expanded"] % 10000:
            print(f"{stats['nodes_expanded']}")

        if mrv_selection:
            empty, cell_candidates = select_unassigned_variable()
        else:
            # Keeps track of empty cells
            empty = None
            cell_candidates = None
            for r in range(len(grid)):  # for each row in grid
                for c in range(len(grid)):  # for each col in grid
                    if grid[r][c] == 0: # if value at [r][c] = 0
                        empty = (r, c)  # empty = a tuple(r, c)
                        break
                if empty is not None:   # if empty is something
                    break


        if empty is None:   # if empty is None
            return True

        r, c = empty    # r, c both are whatever empty is
        # Tries each candidate value (available values) in empty grid positions
        for value in sorted(candidates(grid, r, c)):    # let's try a value
            stats["assignments_tried"] += 1 # now we've tried to place a value
            grid[r][c] = value  # grid[r][c] = value, duh

            allowed = True  # set allowed = True

            
            if not allowed: # if no solution, prune it and increment prune count
                stats["nodes_pruned"] += 1
            elif search():
                return True

            grid[r][c] = 0  # grid[r][c] = 0 if failure to find solution
        stats["nodes_pruned"] += 1 #whole subtree exhausted
        return False

    # If successful, return the grid
    if search():
        return tuple(tuple(row) for row in grid)

    return None
