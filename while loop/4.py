# Write a program to calculate the sum of first n natural numbers using a while loop.
n = int(input("Enter number: "))
sum = 0
i = 1
while i <= n:
 sum += i
 i += 1

print(f"the sum of first {n} natural number is {sum}")
