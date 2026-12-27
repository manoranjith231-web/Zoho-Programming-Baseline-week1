"""Read user input and display a personalised message."""

name = input("Enter your name: ").strip()
while not name:
    print("Name cannot be empty.")
    name = input("Enter your name: ").strip()

try:
    age = int(input("Enter your age in years: "))
    if age < 0:
        raise ValueError
except ValueError:
    print("Please enter a valid non-negative whole number for age.")
else:
    print(f"Hello, {name}! You are {age} years old.")
