# A small shop wants a simple billing program.

# Write a Python program that:

# Takes number of items from the user

# For each item:

# Take item price

# Calculate and print:

# Total bill amount

# Average price of items

d = {}
n = int(input("Enter number of number of items: "))

for i in range(n):
    key = input("Enter item name: ")
    value = int(input("Enter item price: "))
    d[key] = value
     
total_bill = sum(d.values())
print(f"the total bill ammount is {total_bill}")
print("average pric of items: ",total_bill/n)
