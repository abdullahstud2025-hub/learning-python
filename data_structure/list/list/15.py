# Create a list of names and print only names starting with ‘A’.

names = []

for i in range(5):
    names.append(input(f"Enter person {i+1} name: "))


print("Names starting with 'A': ")

for name in names:
    if name.startswith("a"):
        print(name)