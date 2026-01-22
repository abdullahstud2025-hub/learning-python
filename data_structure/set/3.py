# Find common elements between two lists
# 👉 Convert both lists to sets and find common items.


l1 = [1,3,2,3,1,5,6,9]
l2 = [1,6,9,10,2,4,7]

s1 = set(l1)
s2 = set(l2)

common = s1.intersection(s2)
print(common)

# Find elements present in first list but not in second

unique = s1.difference(s2)
print(unique)