# Store employee salaries in a list and find:
# highest salary
# lowest salary
# average salary

salary = []

emp = int(input("Enter number of employees: "))

if emp != 0:
 for i in range(emp):
     salary.append(int(input(f"Enter salary of employee {i+1}: ")))

 higest = max(salary)
 lowest = min(salary)

 print("highest salary: ",higest)
 print("lowest salary: ",lowest)

 avg = sum(salary)/len(salary)

 print("average salary: ",avg)

elif emp == 0:
    print("No employees entered.")