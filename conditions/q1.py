# Take three numbers from the user and print the largest number.
a = int(input("Enter the first number: "))
b = int(input("Enter second number : "))
c = int(input("Enter third number: "))

if a>=b and a>=c:
 print ("a is largest. ")

elif b>=a and b>=c:
    print ("b is the largest: ")
    
else:
    print("c is the largest.")

