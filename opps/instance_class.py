class employee:
    
    company = "samsung"#this is class attributes
    
    def __init__(self,name,salary,bond,company): #this is instance attributes
        self.salary = salary
        self.name = name
        self.bond = bond
        self.company = company
    
    def get_salary(self):
        return self.salary
    
    def get_info(self):
        return f"the name of employee is {self.name} and salary is {self.salary}. The bond is {self.bond} years "

e1 = employee("bubbly",1000,1,"china")
print(e1.company) #will print instance attribute always if present.
print(employee.company) #will print class attrubute 

# object introspection
print(dir(e1))