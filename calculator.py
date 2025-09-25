while True:
    print("Type 'q' at any time to quit.")
    
    # Get first number
    num1 = input("Enter first number: ")
    if num1.lower() == 'q':
        break
    num1 = float(num1)
    
    # Get second number
    num2 = input("Enter second number: ")
    if num2.lower() == 'q':
        break
    num2 = float(num2)
    
    # Get operation
    op = input("Enter operation (+, -, *, /): ")
    if op.lower() == 'q':
        break
    
    # Perform calculation
    if op == '+':
        print(f"Result: {num1} + {num2} = {num1 + num2}")
    elif op == '-':
        print(f"Result: {num1} - {num2} = {num1 - num2}")
    elif op == '*':
        print(f"Result: {num1} * {num2} = {num1 * num2}")
    elif op == '/':
        if num2 != 0:
            print(f"Result: {num1} / {num2} = {num1 / num2}")
        else:
            print("Error: Cannot divide by zero!")
    else:
        print("Invalid operation. Please use +, -, * or /")

print("\nCalculator exited. Goodbye!")
