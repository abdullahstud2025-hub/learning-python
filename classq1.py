#python program to display details about the operating system, working directory, files and directories in the current directory, lists the files and all directories , scan and classofy them as directories and files

import os 

print("\noperating: ",os.name)
print("\nworking directory: ",os.getcwd())

files_and_dirs = os.listdir()
files = []
directories = []

for item in files_and_dirs:
    if os.path.isfile(item):
        files.append(item)
    
    elif os.path.isdir(item):
        directories.append(item)
    
print("\n files: ")
for file in files:
    print(file)

print("\n Directories: ")
for directory in directories:
    print(directory)
