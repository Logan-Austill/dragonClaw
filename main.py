from backtracking import solve_backtracking
from lp_relaxation import LPRelaxation
from board_generator import generate_puzzle, board_printer
import time

board_rows = 3
board_cols = 3
board_empt = 0.5

print("\n")
print(f"Number of board rows = {board_rows}")
print(f"Number of board cols = {board_cols}")
print(f"Empty cells percentage = {board_empt}")

board = generate_puzzle(board_rows, board_cols, board_empt)   # call generate puzzle to, you guessed it

print("\n=== Starting Board ===")
board_printer(board, board_rows, board_cols)

lp = LPRelaxation(N=board_rows * board_cols)

lp_calls = 0

def lp_check(state):
    """
    Was a quick sanity check to make sure the board is solvable
    Now this is our possible solution
    """
    global lp_calls
    lp_calls += 1
    return lp.analyze(state)

# Ordinary backtracking
basic_stats = {}

start = time.perf_counter()
basic_solution = solve_backtracking(
    board,
    stats=basic_stats
)
basic_time = time.perf_counter() - start

print("=== Ordinary Backtracking Solution ===")
if basic_solution:
    board_printer(basic_solution, board_rows, board_cols)
else:
    print("No solution found. \n")

# LP-assisted backtracking
lp_stats = {}

start = time.perf_counter()
lp_solution = solve_backtracking(
    board,
    feasibility_check=lp_check,
    stats=lp_stats,
    max_lp_depth=10     # I think this should ideally be dynamic based on the dimensions of the board
)
lp_time = time.perf_counter() - start

print("=== LP-Assisted Backtracking Solution ===")
if lp_solution:
    board_printer(lp_solution, board_rows, board_cols)
else:
    print("No solution found.\n")

"""
Section for reporting metrics
"""

print("\n--- Ordinary Backtracking ---")
print("Nodes expanded:", basic_stats["nodes_expanded"])
print("Assignments tried:", basic_stats["assignments_tried"])
print(f"Time: {basic_time:.4f} seconds")

print("\n--- LP-Assisted Backtracking ---")
print("Nodes expanded:", lp_stats["nodes_expanded"])
print("Nodes pruned:", lp_stats["nodes_pruned"])
print("Assignments tried:", lp_stats["assignments_tried"])
print("LP calls:", lp_calls)
print(f"Time: {lp_time:.4f} seconds")

# This is for just in casees. I read that the solver can do whatever it wants
if basic_solution != lp_solution:
    print("Warning: Solutions differ!")

if basic_stats["nodes_expanded"] > 0:
    reduction = (
        1 - lp_stats["nodes_expanded"]  # 1 - LP-Relaxation nodes expanded, because the initial expansion is a given
        / basic_stats["nodes_expanded"] # divided by basic backtracking nodes expanded
    ) * 100

    print(f"\nNode reduction: {reduction:.2f}%")

board_printer(board)
