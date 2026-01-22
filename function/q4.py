# Write a function calculate_area(length, width=10) that returns the area of
# a rectangle. Test it by calling the function with:
# Both length and width
# Only length (use default width)

def calculate_area(length, width =10):
    area = length * width
    return area

print(calculate_area(5,4)) # calling the function with Both length and width
print(calculate_area(5))# calling the function with:Only length (use default width)