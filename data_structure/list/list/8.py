# Take 5 numbers from the user and store them in a list.

numbers = []

for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

numbers.sort()
print(numbers)