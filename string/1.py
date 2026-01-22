a = input("Enter a string: ")

# print lengh
print(f"\nthe lenght of a string is {len(a)}")
# print first chracter
print("\nthe first character of sting is: ",a[0])
# print last chracter
print("\nthe last character of sting is: ",a[-1])
# uppercase
print("\nuppercase: ",a.upper())
# Lowercase
print("\nlowercase: ",a.lower())
# Title case
print("\ntitlecase: ",a.title())
# Whether the string contains only alphabets
print("\ncontains only alphabet: ",a.isalpha())
# Whether the string contains only digits
print("\ncontains only digit: ",a.isdigit())
# Whether the string contains only alphanumeric characters
print("\ncontains only alphanumeric: ",a.isalnum())


'''Count and print:

Total number of vowels

Total number of consonants'''

vowels = "aeiouAeiou"
vowel_count = 0
consonent_count = 0
for i in a:
    if i.isalpha():
        if i in vowels:
         vowel_count += 1
        else:
         consonent_count += 1

print(f"\nthe number of vowel character in '{a}' is ",vowel_count)

print(f"\nthe number of consonent character in '{a}' is ",consonent_count)

# Check whether the string is a palindrome or not.
if a == a[::-1]:
    print("\nstring is palindrome")
else:
    print("\nstring is not palindrome")

# Replace all spaces ' ' with underscore _ and print the new string.
new_text = a.replace(" ","_")
print(f"\nNew string is '{new_text}' ")

# Split the string into words and print the list
words = a.split()
print("\nwords list: ",words)

#  Reverse the string
reverse = a[::-1]
print("\nreverse of string is ",reverse)

#  Print each character with index
print("\n characters with index: ")
for i in range(len(a)):
    print(f"index{i}: {a[i]}")

    
 
