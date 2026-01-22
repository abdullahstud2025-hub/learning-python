# Store names of students in a tuple and print only names starting with ‘A’.
n = int(input("Enter number of students: "))
l = []
for i in range(n):
    a = input(f"Enter name of student {i+1}: ").capitalize()
    l.append(a)

students = tuple(l)
for i in students:
    if i.startswith("A"):
        print(i)