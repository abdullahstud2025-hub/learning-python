''' Print the following pattern using a for loop
*
**
***
****'''

for i in range(1,5):
    for j in range(1,i+1):
        print("*",end="")
    print()  
    
# another method
for x in range(1,5):
    print("*"*x)