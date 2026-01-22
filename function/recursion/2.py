# Write a recursive function factorial(n) that returns the factorial of a
# number.


def factorial(n):
    if n == 1 or n==0:
        return n
    else:
     return factorial(n-1)*n

n = int(input("Enter a number: "))
print(factorial(n))