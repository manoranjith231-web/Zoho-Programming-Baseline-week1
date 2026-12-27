"""Exercise 3: classify a number as positive, negative or zero."""

def classify_number(number: float) -> str:
    if number > 0:
        return "Positive"
    if number < 0:
        return "Negative"
    return "Zero"

def main():
    try:
        number = float(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    print(classify_number(number))

if __name__ == "__main__":
    main()
