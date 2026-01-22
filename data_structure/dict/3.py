# Create a dictionary of three friends and their phone numbers. Use:
# keys() to get all names
# values() to get all numbers
# items() to loop over key-value pairs and print them

phn_no = {"arman": 9891944054, "farhan": 807692573, "shahnawaz": 8595021420}

print("all names: ",phn_no.keys())
print("all numbers: ",phn_no.values())

for key, value in phn_no.items():
    print(key,value)
