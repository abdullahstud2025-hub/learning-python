char = input("Enter a string: ")
vowel = "aeiouAEIOU"
vowel_count = 0
consonent_count =0 

for i in char:

    if char.isalpha():
        if i in vowel:
         vowel_count += 1
        else:
         consonent_count += 1
    
print("vowel",vowel_count)
print("consonent",consonent_count)
     
 
