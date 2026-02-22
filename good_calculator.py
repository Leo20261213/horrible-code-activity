# CLEAN CALCULATOR – demonstrates KISS, DRY, and Single Responsibility
# Partner: [Bill Xiang]

def get_number(prompt):
    """Get a number from the user."""
    return float(input(prompt))

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b

def multiply(a, b):
    """Return the product of two numbers."""
    return a * b

def divide(a, b):
    """Return the quotient of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def main():
    """Main program loop."""
    print("Simple Calculator")

    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")

    print("Choose operation: add, subtract, multiply, divide")
    op = input("Operation: ").strip().lower()

    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide
    }

    if op in operations:
        result = operations[op](a, b)
        print("Result:", result)
    else:
        print("Invalid operation.")

if __name__ == "__main__":
    main()
