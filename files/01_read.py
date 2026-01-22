# f = open("files/arman.txt","r")
# c = f.read()
# print(c)
# f.close()

# second method
with open("files/arman.txt","r") as f:
    content = f.read()
    print(content)