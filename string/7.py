'''Take the string " i love python programming " and:
Remove extra spaces from both ends
Convert it to title case
Count how many times "o" appears'''

a = " i love python programming "
b = a.strip()
print(a.strip()) #remove extra spaces from both ends
print(a.lstrip()) #remove extra space from left end
print(a.rstrip()) #remove extra spaces from right end

print("title case:",b.title()) #title case conversion
print("o appears: ",a.count("o")) #number of o appears


# Check if the string "123abc" is alphanumeric

c = "123abc"

print(a.isalnum())