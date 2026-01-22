# Write a function square(num) that returns the square of a given number. Test
# it with different numbers.

def square(num):
    return f"the square of {num} is",num*num

num = int(input("Enter number: "))

print(square(num))