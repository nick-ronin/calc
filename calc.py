def calculate(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a + b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            raise ValueError("Division by zero")
        return a / b
    else:
        raise ValueError("Unknown operation")


if __name__ == "__main__":
    print("Simple Calculator")
    a = float(input("Enter first number: "))
    operation = input("Enter operation (+, -, *, /): ")
    b = float(input("Enter second number: "))

    try:
        print("Result:", calculate(a, b, operation))
    except ValueError as error:
        print("Error:", error)
