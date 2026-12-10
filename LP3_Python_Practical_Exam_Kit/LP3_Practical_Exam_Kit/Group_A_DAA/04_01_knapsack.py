"""Assignment 4: 0/1 knapsack using dynamic programming."""
def knapsack(weights, values, capacity):
    if capacity < 0 or len(weights) != len(values): raise ValueError("Invalid input")
    n = len(weights)
    dp = [[0]*(capacity+1) for _ in range(n+1)]
    for i in range(1, n+1):
        w, v = weights[i-1], values[i-1]
        for c in range(capacity+1):
            dp[i][c] = dp[i-1][c]
            if w <= c: dp[i][c] = max(dp[i][c], v + dp[i-1][c-w])
    selected, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i-1][c]:
            selected.append(i); c -= weights[i-1]
    return dp[n][capacity], selected[::-1], dp

if __name__ == "__main__":
    n = int(input("Number of items: "))
    weights, values = [], []
    for i in range(n):
        w, v = map(int, input(f"Enter weight and value of item {i+1}: ").split())
        weights.append(w); values.append(v)
    capacity = int(input("Knapsack capacity: "))
    best, selected, table = knapsack(weights, values, capacity)
    print("DP table:")
    for row in table: print(*row)
    print("Selected item numbers:", selected)
    print("Maximum value:", best)
    print("Time: O(nW); space: O(nW).")
