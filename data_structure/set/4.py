# 👉 Store IDs of students who play cricket in one set and
# 👉 IDs of students who play football in another set.
# Find:

# students who play both

# students who play only cricket

# students who play at least one game

cricket = {101,102,103,104,110,105}
football = {106,102,101,109,107,108}

both = cricket.intersection(football)
only_cricket = cricket.difference(football)
atleast_one = cricket.union(football)
print("students who play both: ",both)
print("students who play only cricket: ",only_cricket)
print("students who play atleast one game: ",atleast_one)
