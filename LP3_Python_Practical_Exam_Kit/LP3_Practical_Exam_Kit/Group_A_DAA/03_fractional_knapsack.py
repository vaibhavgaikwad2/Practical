"""Assignment 3: Fractional knapsack using greedy value/weight ratio."""
def fractional_knapsack(items, capacity):
    # items are (weight, value, original_item_number)
    if capacity < 0: raise ValueError("Capacity cannot be negative")
    for w, v, _ in items:
        if w <= 0 or v < 0: raise ValueError("Weights must be positive and values non-negative")
    chosen, total = [], 0.0
    for w, v, number in sorted(items, key=lambda x: x[1]/x[0], reverse=True):
        if capacity <= 0: break
        take = min(1.0, capacity / w)
        chosen.append((number, take, v * take))
        total += v * take; capacity -= w * take
    return total, chosen

if __name__ == "__main__":
    n = int(input("Number of items: "))
    items = []
    for i in range(n):
        w, v = map(float, input(f"Enter weight and value of item {i+1}: ").split())
        items.append((w, v, i+1))
    cap = float(input("Knapsack capacity: "))
    total, chosen = fractional_knapsack(items, cap)
    for item, fraction, value in chosen: print(f"Item {item}: take {fraction:.2%}, value={value:.2f}")
    print(f"Maximum value = {total:.2f}")
    print("Time complexity: O(n log n) due to sorting.")
