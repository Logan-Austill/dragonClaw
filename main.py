from backtracking import solve_backtracking
from board_generator import generate_puzzle, board_printer
import time
# only change deinesion of and empty ratio.
board_rows = 3
board_cols = 3
board_empt = 0.5

board = generate_puzzle(board_rows,board_cols, board_empt)

print("\n")
print(f"Number of board rows = {board_rows}")
print(f"Number of board cols = {board_cols}")
print(f"Empty cells percentage = {board_empt}")



# Ordinary backtracking
basic_stats = {}

start = time.perf_counter()
basic_solution = solve_backtracking(
    board,
    stats=basic_stats
)
basic_time = time.perf_counter() - start

#TODO: change name to MRV_Stats 
# MRV backtracking
mrv_stats = {}

start = time.perf_counter()
#TODO: convert to MRV solutions
mrv_solution = solve_backtracking(
    board,
    mrv_selection=True,
    stats=mrv_stats
)
#MRV time
mrv_time = time.perf_counter() - start

"""
Section for reporting metrics
"""

print("\n--- Ordinary Backtracking ---")
print("Nodes expanded:", basic_stats["nodes_expanded"])
print("Assignments tried:", basic_stats["assignments_tried"])
print(f"Time: {basic_time:.4f} seconds")

# change to MRV stats everything below this point
print("\n--- MRV Backtracking ---")
print("Nodes expanded:", mrv_stats["nodes_expanded"])
print("Nodes pruned:", mrv_stats["nodes_pruned"])
print("Assignments tried:", mrv_stats["assignments_tried"])
print(f"Time: {mrv_time:.4f} seconds")


# This is for just in casees. I read that the solver can do whatever it wants
if basic_solution != mrv_solution:
    print("Warning: Solutions differ!")

# The math on this took forever to figure out
if basic_stats["nodes_expanded"] > 0:
    reduction = (
        1 - mrv_stats["nodes_expanded"]  # 1 - MRV-Relaxation nodes expanded, because the initial expansion is a given
        / basic_stats["nodes_expanded"] # divided by basic backtracking nodes expanded
    ) * 100

    print(f"\nNode reduction: {reduction:.2f}%")
print("Original")
board_printer(board)

print("Solved")
if mrv_solution:
    board_printer(mrv_solution)
