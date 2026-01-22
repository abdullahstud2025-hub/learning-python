# Write a program that counts how many vowels are in a given string
a = input("Enter string: ")
vowel = "AEIOUaeiou"
vowel_count = 0
consonent = 0
for i in a:
    if i.isalpha():
       if i in vowel:
         vowel_count += 1
       else:
         consonent += 1

print("vowels: ",vowel_count)
print("consonent: ",consonent)
    