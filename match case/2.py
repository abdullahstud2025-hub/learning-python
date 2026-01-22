# Write a program using match-case to check the grade of a student based on marks.
marks = int(input("Enter your marks: "))

match marks:
    case m if m >=90:
        print("Grade 'A'")
    case m if m>=80:
        print("Grade 'B'")
    case m if m>=70:
        print("Grade 'C'")
    case m if m>=60:
        print("Grade 'D'")
    case _:
        print("Sorry you are Fail")