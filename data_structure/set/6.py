# Store email IDs in a set and:

# add new emails

# remove emails

# check if an email already exists

emails = {"arman@gmail.com", "rahul@yahoo.com", "ayesha@gmail.com"}

while True:
    print("menu")
    print("1.add new emails")
    print("2.remove emails")
    print("3.check if an email already exists")
    print("4.veiw emails")
    print("5.Exit")
    
    choice = int(input("enter your choice(1-4): "))
    
    
    if choice == 1:
        m = int(input("Enter how many emails you want to add: "))
        for i in range(m):
            new_email = input(f"Enter email {i+1}: ")
            if new_email in emails:
                print("email already exists")
            else:
               emails.add(new_email)
               print("added")
    
    elif choice == 2:
         n = int(input("Enter how many emails want to remove: "))
         for i in range(n):
             remv = input(f"Enter email{i+1}: ")
             if remv in emails:
               emails.remove(remv)
               print(remv,"removed")
             else:
                 print(remv,"not found")
    
    elif choice == 3:
        check = input("Enter email: ")
        if check in emails:
            print("Email already exists")
        else:
            print("Not exists")
    
    elif choice == 4:
        print("Emails:",emails)
        
    elif choice == 5:
        print("Exiting program. bye! ")
        break
    
    else:
        print("invalid choice, please try again")
    
    
        
     
    
