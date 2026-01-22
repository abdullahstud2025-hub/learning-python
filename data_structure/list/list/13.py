# Create a shopping list and allow the user to:
# add items
# remove items
# view items

shopping_list = []

while True:
    print("--shopping list menu--")
    print("1.Add item")
    print("2.Remove items")
    print("3.Veiw items")
    print("4.Exit")

    choice = int(input("Enter choice (1-4): "))
    
    if choice == 1:
        num_item = int(input("Enter number of item wants to add: "))
        for i in range(num_item):
            shopping_list.append(input(f"Enter item {i+1}: "))
            print("added")

    elif choice == 2:
        num_remove = int(input("Enter number of items wants to remove: "))
        for i in range(num_remove):
             item = input(f"Enter item {i+1}: ")
             if item in shopping_list:
                 shopping_list.remove(item)
                 print(item,"removed")
             else:
                 print(item,"not found")
                 
    elif choice == 3:
        print(shopping_list)
        
    elif choice == 4:
        print("Exiting program. bye!")
        break
    
    else:
        print("invalid choice. please try again")