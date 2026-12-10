"""Assignment 1: Recursive and non-recursive Fibonacci; complexity comparison."""
def fib_iterative(n):
    if n < 0: raise ValueError("n must be >= 0")
    a, b, out = 0, 1, []
    for _ in range(n):
        out.append(a); a, b = b, a + b
    return out

def fib_recursive(n):
    if n < 0: raise ValueError("n must be >= 0")
    if n <= 1: return n
    return fib_recursive(n-1) + fib_recursive(n-2)

if __name__ == "__main__":
    n = int(input("Enter number of terms: "))
    if n < 0: print("Enter a non-negative integer.")
    else:
        print("Non-recursive:", *fib_iterative(n))
        print("Recursive:    ", *(fib_recursive(i) for i in range(n)))
        print("Complexity: iterative O(n) time, O(1) auxiliary space; naive recursion O(2^n) time, O(n) stack.")
