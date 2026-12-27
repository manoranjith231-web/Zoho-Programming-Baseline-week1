"""Exercise 5: calculate the sum from 1 to n using a loop."""

def sum_natural_numbers(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    total = 0
    for number in range(1, n + 1):
        total += number
    return total

def main():
    try:
        n = int(input("Enter a non-negative integer: "))
        print(f"Sum from 1 to {n} =", sum_natural_numbers(n))
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
