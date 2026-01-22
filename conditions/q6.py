# Take marks and print grade (A/B/C/Fail).
marks = int(input("Enter your marks: "))
if marks >= 90 :
 print("you got grade 'A' " )
elif marks>=80 and marks<90:
    print("you got grade 'B' ")
elif marks>=70 and marks<80:
    print("you got grade 'C" )
else:
    print("sorry you fail")