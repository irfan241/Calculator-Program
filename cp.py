def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b

operations = {1: add, 2: sub, 3: multiply, 4: divide}

while True:
    print("\n" + "=" * 30)
    print("        IS CALCULATOR")
    print("=" * 30)
    print("\n")
    print("  1. Addition        (+)")
    print("  2. Subtraction     (-)")
    print("  3. Multiplication  (x)")
    print("  4. Division        (/)")
    print("  5. Exit()\n")
    try:
        user_choice = int(input("Enter your desired operation (e.g. 2): "))
        if user_choice == 5:
            print("Bye bye")
            break
        elif 1 <= user_choice <= 4:
            num1 = float(input("Enter first number (e.g. 5 or 2.5): "))
            num2 = float(input("Enter second number (e.g. 3 or 1.5): "))
            print("Result:", operations[user_choice](num1, num2))
        else:
            print("Please enter a number between 1 to 5")
    except ValueError:
        print("Please enter a valid number")
    except ZeroDivisionError:
        print("Can not divide by zero")