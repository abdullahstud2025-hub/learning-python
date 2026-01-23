# Open tasks.txt in append mode and add a new line "Task Completed!"

with open("files/tasks.txt","a") as f:
    f.write("\nTask completed\n")