# use a for loop to print  numbers from 1 to 10, but stops the loop is the number is 7 (use break).

for i in range(1,11):
    print(i)
    if i == 7:
        break
print()
    

# print numbers from 1 to 10, skipping the number 5 (use continue)

for i in range(1,11):
    if i == 5:
     continue
    print(i)

print()
#write a loop that goes through numbers 1 to 5, but does nothing for numbers 3
for i in range(1,6):
    match i:
        case 1:
            print("1")
        case 2:
            print("2")
        case 3:
            pass
        case 4:
            print("4")
        case 5:
            print("5")
       
            