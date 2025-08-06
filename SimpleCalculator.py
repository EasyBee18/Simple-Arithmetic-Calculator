# Simple Arithmetic Calculator.

#  define a function to carry out the calculations.
def Arithmetic_calculator():
    # Accept firstNumber and secondNumber from users to perform arithmetic operations(+,-,*,/)

    firstNumber = float(input("Enter the first number: "))
    secondNumber = float(input("Enter the second number: "))
    operation = input("What kind of operation do you want to perform (+, -, *, /): ")

# Perform the Arithmetic operations based on user input
    if operation == '+':
        result = firstNumber + secondNumber
    elif operation == '-':
        result = firstNumber - secondNumber
    elif operation == '*':
        result = firstNumber * secondNumber
    elif operation == '/':
        if secondNumber == 0:
            print("SYNTAX ERROR")
            return
        result = firstNumber / secondNumber
    else:
        print("Invalid operation. Please use +, -, *, or /.")
        return

    # Display the result

    print(f"{firstNumber} {operation} {secondNumber} = {result}")

# Run the calculator by calling the function declared.

Arithmetic_calculator()
