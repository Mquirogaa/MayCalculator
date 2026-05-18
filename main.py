def calculator():
    print("Welcome to the Calculator!")
    print("Type 'q' at any time to quit.\n")

    while True:
        # Get first number
        a = input("Enter first number: ")
        if a.lower() == "q":
            break
        a = float(a)

        # Get second number
        b = input("Enter second number: ")
        if b.lower() == "q":
            break
        b = float(b)

        # Get operation
        op = input("Choose operation (+, -, *, /): ")
        if op.lower() == "q":
            break

        # Perform calculation
        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                print("Error: Cannot divide by zero.\n")
                continue
            result = a / b
        else:
            print("Invalid operation.\n")
            continue

        print("Result:", result, "\n")

    print("Calculator closed.")