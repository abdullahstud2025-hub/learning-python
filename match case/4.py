# Use match-case to perform menu-driven operations.
print("Menu: ")
print("1.Addition")
print("2.Subtraction")
print("3.multiplication")
print("4.division")

choice = int(input("\n Enter choice(1-4): "))

num = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

match choice:
    case 1:
        print(f"{num} + {num2} = {num + num2}")
    case 2:
        print(f"{num} - {num2} = {num - num2}")
    case 3:
        print(f"{num} * {num2} = {num * num2}")
    case 4:
        if num2 != 0:
         print(f"{num} / {num2} = {num / num2}")
        else: 
            print("ERROR: DIVISION BY ZERO ")
    case _:
        print("invalid operation")