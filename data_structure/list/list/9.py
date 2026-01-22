# Access and print the first and last element of a list
a = [33,5,6,84,9,4,5,77]

print(a[0])
print(a[-1])

# Change the 3rd element of a list to 100.

a[2] = 100

print(a)

# Use append() to add a new element to a list.
a.append(5)
# Use insert() to add an element at a specific position.
a.insert(3,6)
print(a)

# Use remove() to delete an element.
a.remove(5)
print(a)

# Use pop() to remove the last element and print it.
a.pop()
print(a)

# Use count() to count how many times a value appears.
print(a.count(6))

a.sort()  #Use sort() to sort a list in ascending order.
a.reverse() #Use reverse() to reverse a list.
print(a)

# Use copy() to copy a list into another list.
list2 = a.copy()
print("copy of the list : ",list2)

# use clear() to remove the all element of the list
a.clear()
print(a)