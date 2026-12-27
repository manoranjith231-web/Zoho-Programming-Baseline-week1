"""Perform basic arithmetic using two numbers."""

def main():
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    print("Addition:", first + second)
    print("Subtraction:", first - second)
    print("Multiplication:", first * second)
    if second == 0:
        print("Division: cannot divide by zero.")
    else:
        print("Division:", first / second)

if __name__ == "__main__":
    main()
