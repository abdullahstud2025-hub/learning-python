#1. Print all elements of a list using a for loop.

#2. Find the sum of all elements in a list.

#3. Find the largest and smallest element in a list.

#4. Count how many even numbers are in a list.

#5. Print only the odd numbers from a list.
# 1.
list1 = [3,5,7,8,2,4,1]

for i in list1:
    print(i)

# 2.
sum = 0
for j in list1:
    sum += j

print("the sum of all elements is: ",sum)

# 3.
largest = max(list1)
smallest = min(list1)
print("the largest number in a list is : ",largest)
print("the smallest number in a list is : ",smallest)

# 4.
even_count = 0
for x in list1:
    if x%2 == 0:
      even_count += 1

print(even_count)

# 5.
list2 = []
for y in list1:
    if y%2 != 0:
      list2.append(y)
     
print("the odd numbers from list is ",list2,end=" ")




