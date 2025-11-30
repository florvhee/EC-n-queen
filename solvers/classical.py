from .abstract_nqueen_solver import AbstractNQueenSolver

class BacktrackingSolver(AbstractNQueenSolver):

    boards: list[list[str]] = []

    def get_diags_from_idx(self, row: int, col: int, n: int) -> list[int]:
        diag = row - col + n-1
        anti_diag = row+col + 2*n-1
        return [diag, anti_diag]

    def init_constraints(self, n: int) -> tuple[list[int], list[int]]:
        col_constraints = [0 for _ in range(n)]
        # We don't remove lonely square so a piece is always on two diagonals at the same time
        n_diag = 4*n - 2 
        diag_constraints = [0 for _ in range(n_diag)]
        return col_constraints, diag_constraints

    def is_valid(self, row: int, col: int, col_cons: list[int], diag_cons: list[int]) -> bool:
        col_validity = not col_cons[col]
        diag_validity = sum([diag_cons[diag] for diag in self.get_diags_from_idx(row, col, len(col_cons))]) == 0
        return col_validity and diag_validity

    def update_constraints(self, row: int, col: int, col_cons: list[int], diag_cons: list[int]) -> None:
        #new_col_cons = [cons for cons in col_cons]
        #new_diag_cons = [cons for cons in diag_cons]
        col_cons[col] = 1
        for diag in self.get_diags_from_idx(row, col, len(col_cons)):
            diag_cons[diag] = 1
        #return new_col_cons, new_diag_cons

    def undo_constraints(self, row: int, col: int, col_cons: list[int], diag_cons: list[int]) -> None:
        col_cons[col] = 0
        for diag in self.get_diags_from_idx(row, col, len(col_cons)):
            diag_cons[diag] = 0

    def update_board(self, board: list[str], col: int, n: int) -> None:
        #new_board = board[:]
        new_line: list[str] = ["." if col != x else "Q" for x in range(n)]
        board.append("".join(new_line))
        #return new_board

    def solve(self, board: list[str], row: int, col: int, n: int, col_cons: list[int], diag_cons: list[int]) -> None:
        if row == n:
            self.boards.append(board[:])
        else:
            for col in range(n):
                if len(self.boards) >= 1:
                    return  # Stop if we already found a solution
                if self.is_valid(row, col, col_cons, diag_cons):
                    self.update_constraints(row, col, col_cons, diag_cons)
                    self.update_board(board, col, n)
                    self.solve(board, row+1, 0, n, col_cons, diag_cons)
                    board.pop()
                    self.undo_constraints(row, col, col_cons, diag_cons)


    def solveNQueens(self, n: int) -> list[list[str]]:
        self.boards = []
        col_cons, diag_cons = self.init_constraints(n)
        self.solve([], 0, 0, n, col_cons, diag_cons)
        return self.boards