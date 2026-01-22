#1. Reverse a list without using reverse().

# Check whether a given element exists in a list or not.

# Remove duplicate elements from a list.

# Merge two lists into one.

# Find the second largest element in a list.

# Separate even and odd numbers into two lists.

# 1.
list1 = [5,6,22,5,66,35,43,65,67,33,83]

print(list1[::-1])

# 2.
# x = int(input("Enter a element to search: "))
# if x in list1:
#     print("exists")
# else:
#     print("not exist in a list")

#3.
# list2 = [55,75,3,2,21,53]
# merge = list1 + list2

# print("merged list: ",merge)

# 4.
# unique = list(set(list1))
# unique.sort()
# print(unique[-2])

# 5. 
even = []
odd = []
for i in list1:
    if i%2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("even list: ",even)
print("odd list: ",odd)
    

        