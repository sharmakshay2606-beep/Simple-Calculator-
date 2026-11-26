"""
Simple Calculator
Concepts used: Functions, Exception Handling
"""
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b
def power(a, b):
    return a ** b
def modulus(a, b):
    return a % b
def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")
def show_menu():
    print("\t\t===== SIMPLE CALCULATOR =====")
    print()
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Modulus (%)")
    print("7. Exit")
def calculate(choice, a, b):
    """Call the right function based on the user's choice."""
    operations = {
        "1": (add, "+"),
        "2": (subtract, "-"),
        "3": (multiply, "*"),
        "4": (divide, "/"),
        "5": (power, "^"),
        "6": (modulus, "%"),
    }
    func, symbol = operations[choice]
    result = func(a, b)
    print(f"Result: {a} {symbol} {b} = {result}")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "7":
            print("Thank you for using the calculator. Goodbye!")
            break

        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid choice! Please select a number between 1 and 7.")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            calculate(choice, a, b)
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except OverflowError:
            print("Error: The result is too large to calculate.")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            print("-" * 30)

if __name__ == "__main__":
    main()