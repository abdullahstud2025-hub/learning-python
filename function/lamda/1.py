# Write a lambda function that adds two numbers and test it.

sum = lambda x,y: x+y

x = int(input("Enter first number: "))
y = int(input("Enter first number: "))

print(f"the sum of {x} and {y} is ",sum(x,y))