# Takes a list of numbers from the user

# Creates a tuple of unique even numbers from that list

# Finds the second largest number from that tuple

# Prints:

# the tuple

# the second largest even number

l = []
n = int(input("Enter number of elements: "))
for i in range(n):
    l.append(int(input(f"enter element {i+1}: ")))



for i in l:
    if i%2 != 0:
     l.remove(i)
     
s = set(list(l))
t =  tuple(set(s))
print(t)
    
# se1 = set(t)
# se1.sort()

# tup1 = tuple(se1)
# print(tup1[-2])

lst = list(t)
lst.sort()
print(lst[-2])
