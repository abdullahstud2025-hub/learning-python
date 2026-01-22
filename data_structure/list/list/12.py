# Store marks of students in a list and find average marks.

marks = []
for i in range(5):
    marks.append(int(input(f"Enter marks of student {i+1} : ")))

total_marks = 0
for j in marks:
    total_marks += j

avg = total_marks/5

print("average marks of the students is: ",avg)
    
