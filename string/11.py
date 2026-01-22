# Take a user input string and check if it is a palindrome (same forwards and backwards)

a = input("Enter string: ")

if a == a[::-1]:
    print("the given string is palindrome")
else:
    print("the given string is not palindrome")