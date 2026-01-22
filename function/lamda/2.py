# Create a list [1, 2, 3, 4, 5] and use map() with a lambda function to get
# their squares.
square = lambda x: x*x

l = [1,2,3,4,5]


print(list(map(square,l)))