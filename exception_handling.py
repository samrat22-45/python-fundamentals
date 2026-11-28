# Exception handling
try:
    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))
    result = first / second
    print("Result:", result)
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("A number cannot be divided by zero.")
finally:
    print("Program finished.")
