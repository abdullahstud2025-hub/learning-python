'''A company wants to build a simple employee performance system.

You are asked to write a Python program that:

Takes number of employees as input

For each employee:

Take Employee ID

Take monthly sales amount

Based on sales amount, assign performance grade

At the end:

Print total sales

Print average sales

Print employee IDs with Grade A

📊 Grading Rules
Sales Amount	Grade
≥ 90,000	A
≥ 70,000	B
≥ 50,000	C
< 50,000	D'''

emp = int(input("Enter no. of employee"))
for i in range (emp + 1 ):
    a=int(input("Emp id: "))
    b=int(input("Emp monthly_sale: "))
    

if b >= 90000:
    print("Grade A")
elif b >= 70000:
    print("Grade B")
elif b >= 50000:
    print("Grade C")
else:
    print("Grade D")
    
    