# From a list of numbers:

# create a set of unique odd numbers

# find the largest odd number

l = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    l.append(int(input(f"Enter number {i+1}: ")))
print("the given list: ",l)
s = set()
for i in l:
    if i%2 != 0:
        s.add(i)
print("set of unique odd number: ",s)

if len(s) > 0:
    print("largest odd number: ",max(s))
else:
    print("set is emputy")
