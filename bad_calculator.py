# HORRIBLE CALCULATOR – intentionally bad code
# Partner: [Bill Xiang]

# This function does EVERYTHING badly
def calculator():
    print("Welcome to the calculator")
    x = input("Enter first number: ")
    y = input("Enter second number: ")

    # convert inside giant function
    x = int(x)
    y = int(y)

    # repeated code everywhere (violates DRY)
    print("Choose operation: add, subtract, multiply, divide")
    op = input("Operation: ")

    if op == "add":
        print("The result is: " + str(x + y))
    elif op == "subtract":
        print("The result is: " + str(x - y))
    elif op == "multiply":
        print("The result is: " + str(x * y))
    elif op == "divide":
        if y != 0:
            print("The result is: " + str(x / y))
        else:
            print("Error")
    else:
        print("Invalid")

calculator()
