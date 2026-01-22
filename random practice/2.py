# write a program to count odd and even numbers between 1 to 200
odd = 0
odd_sum = 0
even = 0
even_sum = 0
for i in range(2,201,2):
    even += 1
    even_sum += i
    

for i in range(1,201,2):
     odd += 1
     odd_sum += i
    
print("the even numbers between 1 to 200 is ",even)
print("sum of even",even_sum)
print("the odd numbers between 1 to 200 is ",odd)
print("sum of odd",odd_sum)


