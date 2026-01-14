"""
Calculator Program

This program takes two numbers and an operator from the user
and performs basic arithmetic operations using functions.
"""

# Take two numbers as input from the user
num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))

# Ask the user to choose an arithmetic operator
operator = input("choose any one of these operators: + - x / = ")

# Function to add two numbers
def add(a, b):
    return a + b

# Function to subtract second number from first
def subtract(a, b):
    return a - b

# Function to multiply two numbers
def multiply(a, b):
    return a * b

# Function to divide first number by second
def divide(a, b):
    return a / b

# Perform calculation based on the selected operator
if operator == "+":
    print(add(num1, num2))
elif operator == "-":
    print(subtract(num1, num2))
elif operator == "x":
    print(multiply(num1, num2))
else:
    print(divide(num1, num2))
