"""Exercise 4: print a multiplication table using a loop."""

def multiplication_table(number: int, limit: int = 10) -> list[str]:
    return [f"{number} x {i} = {number * i}" for i in range(1, limit + 1)]

def main():
    try:
        number = int(input("Enter an integer: "))
        limit = int(input("How many rows? (default suggestion: 10): "))
        if limit < 1:
            raise ValueError
    except ValueError:
        print("Please enter whole numbers and a row count greater than zero.")
        return
    print("\n".join(multiplication_table(number, limit)))

if __name__ == "__main__":
    main()
