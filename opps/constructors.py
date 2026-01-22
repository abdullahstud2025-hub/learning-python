class employee:
    
    def __init__(self,name,salary,bond):
        self.salary = salary
        self.name = name
        self.bond = bond
    
    def get_salary(self):
        return self.salary
    
    def get_info(self):
        return f"the name of employee is {self.name} and salary is {self.salary}. The bond is {self.bond} years "


e1 = employee("arman",50000,4)
print(e1.get_info())
print(e1.get_salary())
