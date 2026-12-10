"""Assignment 5: N-Queens backtracking. Optionally fix the first queen at row,col (1-based)."""
def solve_n_queens(n, first=None):
    if n <= 0: raise ValueError("N must be positive")
    board = [-1] * n
    if first is not None:
        r, c = first[0]-1, first[1]-1
        if not (0 <= r < n and 0 <= c < n): raise ValueError("Fixed queen is outside board")
        board[r] = c
        # For this row-wise solver, fixed first queen must be in row 1.
        if r != 0: raise ValueError("Enter the fixed first queen in row 1.")
    def safe(row, col):
        return all(board[r] != col and abs(board[r]-col) != abs(r-row)
                   for r in range(row) if board[r] != -1)
    def backtrack(row):
        if row == n: return True
        if board[row] != -1: return backtrack(row+1)
        for col in range(n):
            if safe(row, col):
                board[row] = col
                if backtrack(row+1): return True
                board[row] = -1
        return False
    return board[:] if backtrack(0) else None

if __name__ == "__main__":
    n = int(input("Enter N: "))
    fixed = input("Fixed first queen column in row 1 (press Enter for automatic): ").strip()
    solution = solve_n_queens(n, (1, int(fixed)) if fixed else None)
    if solution is None: print("No solution exists for this fixed position.")
    else:
        for r in range(n): print(" ".join("Q" if solution[r] == c else "." for c in range(n)))
        print("Queen columns (1-based):", [c+1 for c in solution])
    print("Backtracking explores safe placements and reverses a choice when it blocks completion.")
