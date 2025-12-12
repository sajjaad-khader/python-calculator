"""
Simple Calculator Program
Supports basic arithmetic operations: addition, subtraction, multiplication, division, and long division.
"""


def add(a, b):
    """Adds two numbers and returns the result."""
    return a + b


def subtract(a, b):
    """Subtracts the second number from the first and returns the result."""
    return a - b


def multiply(a, b):
    """Multiplies two numbers and returns the result."""
    return a * b


def divide(a, b):
    """Divides the first number by the second and returns the result."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def long_divide(a, b):
    """Performs long division and returns quotient and remainder."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    quotient = int(a // b)
    remainder = a % b
    return quotient, remainder


def main():
    """Main function to run the calculator with user input."""
    print("Python Calculator")
    print("=" * 40)
    print("Available operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Long Division (quotient & remainder)")
    print("6. Exit")
    print("=" * 40)

    while True:
        choice = input("\nSelect operation (1-6): ")

        if choice == '6':
            print("Thank you for using the calculator!")
            break

        if choice not in ['1', '2', '3', '4', '5']:
            print("Invalid choice. Please select 1-6.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                result = add(num1, num2)
                print(f"{num1} + {num2} = {result}")
            elif choice == '2':
                result = subtract(num1, num2)
                print(f"{num1} - {num2} = {result}")
            elif choice == '3':
                result = multiply(num1, num2)
                print(f"{num1} * {num2} = {result}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            elif choice == '5':
                quotient, remainder = long_divide(num1, num2)
                print(f"{num1} ÷ {num2} = {quotient} remainder {remainder}")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
