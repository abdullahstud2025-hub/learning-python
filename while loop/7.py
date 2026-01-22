# Write a program that keeps asking the user to enter a password until they enter the correct one.

password = "Arman123"

check = input("Enter password: ")

while (check != password):
    check = input("wrong password! Try again: ")
 
print("success! you are logged in")