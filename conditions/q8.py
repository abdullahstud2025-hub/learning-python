# Check whether a number is a multiple of both 3 and 5.
num = int(input("Enter a number: "))

if num%5==0 and num%3==0:
    print("yes it is multiple of both 3 and 5")

elif num%5==0:
    print("it is multiple of 5")

elif num%3==0:
    print("it is multiple of 3")

else:
    print("it is not a multiple of both 3 and 5")
