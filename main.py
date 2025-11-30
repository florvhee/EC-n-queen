from solvers.classical import BacktrackingSolver
from solvers.ec_nqueen import ECNQueenSolver
import time

def display_solution(solution: list[str]) -> None:
    for row in solution:
        print(row)

def main():
    print("Hello from ec-n-queen!")
    solver = BacktrackingSolver()
    start = time.time_ns()
    solution = solver.solveNQueens(8)
    end = time.time_ns()
    display_solution(solution[0])
    print(f"Time taken for backtracking: {(end - start)/1000000} miliseconds")

    solver_ec = ECNQueenSolver(8)
    start_ec = time.time_ns()
    solution_ec = solver_ec.solveNQueens(8)
    end_ec = time.time_ns()
    display_solution(solution_ec[0])
    print(f"Time taken for evolutionary computation: {(end_ec - start_ec)/1000000} miliseconds")





if __name__ == "__main__":
    main()
