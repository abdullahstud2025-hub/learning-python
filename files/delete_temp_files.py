# Create a script that deletes all .tmp files from the current directory using os
# and os.remove() .

import os

files = os.listdir()

for file in files:
    if file.endswith(".tmp"):
        os.remove(file)
        print(f"Deleted: {file}")

print("ALl .tmp file is deleted.")