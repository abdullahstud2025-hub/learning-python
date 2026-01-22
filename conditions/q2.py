# Take a number from the user and check:
# Whether it is even or odd

a = int(input("Enter a number to check it is even or odd: "))

if a%2 == 0:
    print("even number")
else:
    print("odd number")
    
# Whether it is positive, negative, or zero

b = float(input("Enter a number to check it is positive, negative, or zero: "))

if b < 0:
    print("it is negative number")

elif b > 0:
    print("it is positive number: ")

else:
    print("it is 0")