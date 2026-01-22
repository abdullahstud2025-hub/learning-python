# Create a program that counts how many even and odd numbers are between 1 to 100
even = 0
odd = 0
for i in range(1,101):
    if i%2 == 0:
     even += 1
    else:
     odd += 1
print("number of even numbers bwtween 1 to 100 is ",even)
print("number of odd numbers between 1 to 100 is ",odd)
