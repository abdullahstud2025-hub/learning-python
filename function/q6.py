# Write a function multiply(a, b) that has a proper docstring explaining what
# it does. Then use help(multiply) to display the docstring.

def multiply(a,b):
    '''this function print the multiplication of two numbers'''
    return a*b
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(multiply.__doc__)
print(multiply(a,b))
