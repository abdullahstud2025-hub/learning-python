# Write a program using match-case to perform basic calculator operations (add, subtract, multiply, divide).

num = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operation = input("Enter operation(+ , -, *, /) : ")

match operation:
    case '+':
        print(f"{num} + {num2} = {num + num2}")
    case '-':
        print(f"{num} - {num2} = {num - num2}")
    case '*':
        print(f"{num} * {num2} = {num * num2}")
    case '/':
        if num2 != 0:
         print(f"{num} / {num2} = {num / num2}")
        else: 
            print("ERROR: DIVISION BY ZERO ")
    case _:
        print("invalid operation")
        