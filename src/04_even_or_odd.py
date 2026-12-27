"""Exercise 1: determine whether an integer is even or odd."""

def classify_even_odd(number: int) -> str:
    return "Even" if number % 2 == 0 else "Odd"

def main():
    try:
        number = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return
    print(f"{number} is {classify_even_odd(number)}.")

if __name__ == "__main__":
    main()
