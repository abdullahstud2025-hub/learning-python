# Store your marks in 5 subjects and calculate the total.
maths = int(input("Enter your maths marks: "))
coa = int(input("Enter your coa marks: "))
php = int(input("Enter your php marks: "))
pom = int(input("Enter your pom marks: "))
python = int(input("Enter your python marks: "))

sum = maths + coa + php + pom + python
average = sum/5
print("total marks : ",sum)
print("Average marks: ",average)
# Assign the same value to three different variables in one line.
a,b,c = 5,10,15
print(a,b,c)