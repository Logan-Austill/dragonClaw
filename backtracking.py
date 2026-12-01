from board import validate_board, candidates, consistent

def solve_backtracking(board, feasibility_check=None, stats=None, max_lp_depth=12):
    validate_board(board)

    if stats is None:
        stats = {}

    stats["nodes_expanded"] = 0
    stats["nodes_pruned"] = 0
    stats["assignments_tried"] = 0
    stats["lp_solved_early"] = False

    if not consistent(board):
        return None

    grid = [list(row) for row in board]

    def search(depth=0):
        stats["nodes_expanded"] += 1

        empty = None
        for r in range(len(grid)):
            for c in range(len(grid)):
                if grid[r][c] == 0:
                    empty = (r, c)
                    break
            if empty is not None:
                break

        if empty is None:
            return True

        r, c = empty

        for value in sorted(candidates(grid, r, c)):
            stats["assignments_tried"] += 1
            grid[r][c] = value

            allowed = True

            # Trigger by search depth rather than number of nodes expanded
            # Now that we have our fancy loop cycle we can keep track of depth
            if feasibility_check is not None and depth < max_lp_depth:
                state = tuple(tuple(row) for row in grid)
                lp_res = feasibility_check(state)

                if lp_res.status == "infeasible":
                    allowed = False
                    stats["nodes_pruned"] += 1
                elif lp_res.integral and lp_res.solution is not None:
                    # Copy the integral LP solution directly into grid and call it a day
                    for rr in range(len(grid)):
                        grid[rr] = list(lp_res.solution[rr])
                    stats["lp_solved_early"] = True
                    return True

            # Fancy way to exit loop
            if allowed and search(depth + 1):
                return True

            grid[r][c] = 0

        return False

    # Fancy way to enter loop
    if search():
        return tuple(tuple(row) for row in grid)

    return None
