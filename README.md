# Simple Arithmetic Calculator

## Overview
This is a simple arithmetic calculator program written in Python. It allows users to perform basic arithmetic operations (addition, subtraction, multiplication, and division) on two numbers.

## Features
- Supports four basic operations: +, -, *, /
- Handles division by zero with an error message
- Validates user input for operations
- Displays the calculation in an easy-to-read format

## How to Use
1. Run the program in a Python environment
2. Enter the first number when prompted
3. Enter the second number when prompted
4. Specify the operation you want to perform (+, -, *, /)
5. The program will display the result or an error message if the input is invalid

## Example
```
Enter the first number: 30
Enter the second number: 20
What kind of operation do you want to perform (+, -, *, /): *
30.0 * 20.0 = 600.0
```

## Error Handling
- Displays "SYNTAX ERROR" when attempting to divide by zero
- Shows "Invalid operation" message when an unsupported operator is entered

## Requirements
- Python 3.x

## How to Run
Simply execute the Python script in your terminal or IDE:
```
python calculator.py
```

## Notes
- The program currently only processes two numbers at a time
- Only basic arithmetic operations are supported
- The program terminates after each calculation (does not loop)
