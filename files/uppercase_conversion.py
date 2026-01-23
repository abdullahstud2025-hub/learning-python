# Write a program that reads a file and creates another file with all words
# converted to uppercase.

with open("files/developer story.txt","r") as f:
    content = f.read()

upper_content = content.upper()

with open("files/developer story uppercase.txt","w") as f2:
    f2.write(upper_content)


print("New file created with uppercase content.")