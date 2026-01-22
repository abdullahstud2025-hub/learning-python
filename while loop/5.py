# Write a program to print the multiplication table of a number using a while loop.
n = int(input("Enter a number to print its table: "))
i = 1
while i <= 10:
 print(f"{n} x {i} = {n*i}")
 i += 1