"""Exercise 2: find the largest of three numbers."""

def largest_of_three(first: float, second: float, third: float) -> float:
    return max(first, second, third)

def main():
    try:
        values = [float(input(f"Enter number {i}: ")) for i in range(1, 4)]
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return
    print("Largest number:", largest_of_three(*values))

if __name__ == "__main__":
    main()
