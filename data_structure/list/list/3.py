# print multiplication table using list
# a list contaning a table of given number

a = int(input("Enter a number: "))
table = []

for i in range (1,11):
    table.append(a*i)


print(table)

# shortcut method 

table_shortcut = [a*i for i in range(1,11) ]  #list comprehensions

print(table_shortcut)



# to find square

squared = [i**2 for i in range(1,10)]
print(squared)