# Write a function that returns the sum of digits of a number.

def sum_of_digit(n):
    if n ==1 or n == 0:
        return n
    else:
        return (n%10) + sum_of_digit(n//10)

n = int(input("Enter a digit:"))
print(sum_of_digit(n))