# Create a tuple coordinates = (10, 20) and print both elements.
coordinates = (10, 20)
print(coordinates)
print(coordinates[0])
print(coordinates[1])

# Try to modify the tuple by setting coordinates[0] = 50 — note what
# happens.

# coordinates[0] = 50 tuple is immutable does not support item assignment

# Convert the tuple to a list, change its first element to 50 , and convert it back
# to a tuple.
list1 = list(coordinates)
print(list1)
list1[0] = 50
updated_tuple = tuple(list1)

print(updated_tuple)