'''Print the following pattern:

* * * * *
* * * *
* * *
* *
*'''

for i in range(5,0,-1):
    for j in range(i):
      print("*",end="")
    print()
    
# diff way
for i in range(5,0,-1):
 print("*"*i)