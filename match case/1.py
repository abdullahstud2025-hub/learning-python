# Write a Python program using match-case to print the day name based on a number (1–7)

day = int(input("Enter a number to find day: "))

match day:
    case 1:
        print("today is monday")
    case 2:
        print("today is tuesday")
    case 3:
        print("today is wednesday")
    case 4:
        print("today is thursday")
    case 5:
        print("today is friday")
    case 6:
        print("today is saturday")
    case 7:
        print("today is sunday")