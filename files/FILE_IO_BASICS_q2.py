# Open notes.txt , read its content, and print it to the console.

# f = open("files/note.txt","r")
# content = f.read()
# print(content)
# f.close()


#2
with open("files/note.txt","r") as f:
   print(f.read())
    