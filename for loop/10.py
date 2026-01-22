# Print factorial of a number using a loop.
num = int(input("Enter a number: "))
fact = 1

if num<0:
 print("enter positive number")
elif num == 0:
    print("factorial of 0 is 1")
else:
 for i in range (1,num+1):
    fact = fact *i
 print(f"factorial of {num} is ",fact)