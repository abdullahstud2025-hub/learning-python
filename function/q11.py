# Write a program using functions to:

# calculate total marks

# calculate average

# find grade of a student

def student(python,maths,english,php,pom):
    total_marks = python + maths + english + php + pom
    return total_marks

def average(total_marks):
    average = total_marks/5
    return average

def  grade(total_marks):
    if total_marks >=400:
        return "grade A"
    elif total_marks >=300:
        return "grade B"
    elif total_marks >= 200:
        return "grade c"
    else:
        return "grade d"

python = int(input("Enter python marks: "))
maths = int(input("Enter maths marks: "))
english = int(input("Enter english marks: "))
php = int(input("Enter php marks: "))
pom = int(input("Enter pom marks: "))

total_marks = student(python,maths,english,php,pom)
avg = average(total_marks)
grade = grade(total_marks)

print("total marks: ",total_marks)
print("average: ",avg)
print("grade: ",grade)
