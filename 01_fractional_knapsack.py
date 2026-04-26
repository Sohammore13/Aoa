def fractional_knapsack(capacity, items):
    items_with_ratio = sorted(
        [(v, w, v / w) for v, w in items],
        key=lambda x: x[2],
        reverse=True
    )

    total_value = 0.0
    remaining_capacity = capacity

    print(f"\n{'Item':<6} {'Value':<8} {'Weight':<8} {'Ratio':<10} {'Taken':<12} {'Value Added'}")
    print("-" * 60)

    for i, (value, weight, ratio) in enumerate(items_with_ratio):
        if remaining_capacity == 0:
            break

        if weight <= remaining_capacity:
            fraction = 1.0
            remaining_capacity -= weight
            added_value = value
        else:
            fraction = remaining_capacity / weight
            added_value = value * fraction
            remaining_capacity = 0

        total_value += added_value
        print(f"{i+1:<6} {value:<8} {weight:<8} {ratio:<10.2f} {fraction:<12.4f} {added_value:.2f}")

    return total_value


if __name__ == "__main__":
    print("=" * 60)
    print("       FRACTIONAL KNAPSACK (Greedy Strategy)")
    print("=" * 60)

    capacity = 50
    items = [(60, 10), (100, 20), (120, 30)]

    print(f"\nKnapsack Capacity : {capacity}")
    print(f"Items (value, weight): {items}")

    max_val = fractional_knapsack(capacity, items)
    print(f"\nMaximum Value in Knapsack: {max_val:.2f}")

    print("\n" + "=" * 60)

    capacity2 = 15
    items2 = [(10, 2), (5, 3), (15, 5), (7, 7), (6, 1), (18, 4), (3, 1)]

    print(f"\nKnapsack Capacity : {capacity2}")
    print(f"Items (value, weight): {items2}")

    max_val2 = fractional_knapsack(capacity2, items2)
    print(f"\nMaximum Value in Knapsack: {max_val2:.2f}")
