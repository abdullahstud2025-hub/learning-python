# find the sum of n even natural numbers take input from user.

num = int(input("Enter a number: "))
sum = 0
for i in range(1,num+1):
    if i %2 == 0:
     sum += i
print(f"the sum of even numbers is {sum}") 
