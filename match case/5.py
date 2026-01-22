# Write a program using match-case to check whether a number is positive, negative, or zero.
num = int(input("Enter a number: "))

match num:
    case m if m>0:
        print("positive number")
    case m if m<0:
        print("negative number")
    case m if m==0:
        print("zero")
    case _:
        print("Invalid input")