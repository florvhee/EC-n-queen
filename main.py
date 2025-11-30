from solvers.classical import BacktrackingSolver
import time

def main():
    print("Hello from ec-n-queen!")
    solver = BacktrackingSolver()
    start = time.time_ns()
    solution = solver.solveNQueens(8)
    end = time.time_ns()
    print(solution)
    print(f"Time taken: {(end - start)/1000000} miliseconds")


if __name__ == "__main__":
    main()
