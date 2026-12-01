from dataclasses import dataclass
from math import isqrt
import pulp
from board import validate_board, consistent

@dataclass
class LPResult:
    status: str
    integral: bool = False
    solution: tuple | None = None

class LPRelaxation:
    """
    Now we are creating one LP Model per solve
    Previously we were creating a new one with every check
    """
    def __init__(self, N=9):
        self.N = N
        self.n = isqrt(N)
        if self.n * self.n != N:
            raise ValueError("Board size must be n^2.")

        self.cells = range(N)
        self.digits = range(1, N + 1)   # face palm here

        # Build the base model once
        self.model = pulp.LpProblem("SudokuRelaxation", pulp.LpMinimize)
        self.x = pulp.LpVariable.dicts(
            "x",
            (self.cells, self.cells, self.digits),
            lowBound=0,
            upBound=1,
            cat=pulp.LpContinuous
        )
        self.model += 0

        # Structural constraints are locked in
        for r in self.cells:
            for c in self.cells:
                self.model += pulp.lpSum(self.x[r][c][v] for v in self.digits) == 1

        for r in self.cells:
            for v in self.digits:
                self.model += pulp.lpSum(self.x[r][c][v] for c in self.cells) == 1

        for c in self.cells:
            for v in self.digits:
                self.model += pulp.lpSum(self.x[r][c][v] for r in self.cells) == 1

        for br in range(0, N, self.n):
            for bc in range(0, N, self.n):
                for v in self.digits:
                    self.model += pulp.lpSum(
                        self.x[r][c][v]
                        for r in range(br, br + self.n)
                        for c in range(bc, bc + self.n)
                    ) == 1

        # Reuse the solver instance as well
        self.solver = pulp.PULP_CBC_CMD(msg=False)

    def analyze(self, board):
        n = validate_board(board)
        if n != self.n:
            raise ValueError(f"Expected board of size {self.N}x{self.N}")

        if not consistent(board):           # Easy way to check for an acceptable board
            return LPResult("infeasible")

        # Update bounds instead of adding or removing constraints
        for r in self.cells:
            for c in self.cells:
                val = board[r][c]
                for v in self.digits:
                    if val == 0:                        # bound updates for blanks
                        self.x[r][c][v].lowBound = 0
                        self.x[r][c][v].upBound = 1
                    elif v == val:                      # bound updates for assigned digits
                        self.x[r][c][v].lowBound = 1
                        self.x[r][c][v].upBound = 1
                    else:                               # bound updates for other digits
                        self.x[r][c][v].lowBound = 0
                        self.x[r][c][v].upBound = 0

        status = self.model.solve(self.solver)

        if pulp.LpStatus[status] == "Infeasible":
            return LPResult("infeasible")
        if pulp.LpStatus[status] != "Optimal":
            return LPResult("unknown")

        # This is no longer wasted
        tolerance = 1e-6
        integral = all(
            abs(pulp.value(self.x[r][c][v]) - round(pulp.value(self.x[r][c][v]))) < tolerance
            for r in self.cells
            for c in self.cells
            for v in self.digits
        )

        if not integral:
            return LPResult("feasible", integral=False)

        solution = tuple(
            tuple(
                next(v for v in self.digits if pulp.value(self.x[r][c][v]) > 0.5)
                for c in self.cells
            )
            for r in self.cells
        )

        return LPResult(status="feasible", integral=True, solution=solution)
