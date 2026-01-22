# Write a recursive function sum_of_n_natural_numbers(n) that returns the sum of all numbers
# to a given number.

# sum(0) = 0
# sum(1) = 0+1
# sum(2) = 0+1+2
# sum(3) = 0+1+2+3
# sum(n) = n(n+1)/2

def sum(n):
    if n == 0:
        return 0
    else:
     return n*(n+1)/2

n = int(input("Enter a number: "))
print(f"the sum of {n} natural numbers is: ",sum(n))