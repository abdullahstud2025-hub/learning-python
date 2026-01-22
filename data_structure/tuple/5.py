# Reverse a tuple.

# Remove duplicate elements from a tuple.

# Find the second largest element in a tuple.

# Separate even and odd numbers from a tuple into two tuples.


a =(2,45,6,7,2,6,22)

# b = a[::-1]

# print(b)

#2
# method 1
# new_tuple = tuple(set(a))
# print(new_tuple)

# method 2
# l = []
# for i in a:
#     if i not in l:
#         l.append(i)

# new_tuple = tuple(l)
# print(new_tuple)

#3
# l = []
# for i in a:
#     l.append(i)

# l.sort()
# newtuple = tuple(l)
# print("second largest ",newtuple[-2])

# newtuple = tuple(sorted(a))
# print(newtuple[-2])

