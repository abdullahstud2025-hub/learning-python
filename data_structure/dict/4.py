# Write a program that merges two dictionaries into one
d1 = {"name": "arman","age": 20,"roll": 5}
d2 = {"address": "jogabai","city": "delhi"}

# method 1
d1.update(d2)
print(d1)

# method 2
merged = {**d1,**d2}
print(merged)

# method 3
merged2 = {}
for i in d1:
    merged2[i] = d1[i]
for i in d2:
    merged2[i] = d2[i]

print(merged)