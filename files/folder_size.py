# Write a Python command-line tool that takes a folder name and prints the
# total size of all files inside it (use os.path.getsize() ).

import os
import sys

folder = sys.argv[1]   

total = 0

for file in os.listdir(folder):        # folder ke andar ke sab naam
    path = folder + "/" + file         # full path banaya
    if os.path.isfile(path):            # agar file hai
        size = os.path.getsize(path)    # size nikala
        total = total + size            # total me add

print("Total size:", total, "bytes")
