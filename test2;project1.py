def div(a, b):
    return a / b


def mul(a, b):
    return a * b


def sub(a, b):
    return a - b


def add(a, b):
    return a + b


try:
    operation = input(
        "Please choose your option for today mul/div/add/sub: ").lower()
    if operation == "mul":
        num1 = int(input("Please enter the first number to be multiplied: "))
        num2 = int(input("Please enter the second number to be multiplied: "))
        print(f"The product of {num1} and {num2} is {mul(num1, num2)}")
    elif operation == "div":
        num1 = int(input("Please enter the dividend: "))
        num2 = int(input("Please enter the divisor: "))
        print(f"The quotient of {num1} and {num2} is {div(num1, num2)}")
    elif operation == "add":
        num1 = int(input("Please enter the first number: "))
        num2 = int(input("Please enter the second number: "))
        print(f"The sum of {num1} and {num2} is {add(num1, num2)}")
    elif operation == "sub":
        num1 = int(
            input("Please enter the number you want the other number to subtract: "))
        num2 = int(
            input(f"Please enter the number to be subtracted from {num1}: "))
        print(f"The difference of {num1} and {num2} is {sub(num1, num2)}")
    else:
        raise SyntaxError
except ZeroDivisionError:
    print("You cant divide with zero")
    if operation == "div":
        num1 = int(input("Please enter the dividend: "))
        num2 = int(input("Please enter the divisor: "))
except SyntaxError:
    print("Please only choose from these options mul/div/add/sub")
except ValueError:
    print("Please enter what is asked")
