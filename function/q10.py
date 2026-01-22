# Write four different functions:

# add(a, b)

# sub(a, b)

# mul(a, b)

# div(a, b)
# and call them from the main program.

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    if b == 0:
        return "divisible by zero is not allowed "
    return a/b

x = int(input("Enter first number: "))
y = int(input("ENter second number: "))

print("Addition",add(x,y))
print("Subtraction",sub(x,y))
print("multiplication",mul(x,y))
print("division",div(x,y))