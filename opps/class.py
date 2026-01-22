class employee:
    company = "Hp"
    def get_salary(self): #self is important here because self is way to reference the object of the class which is being created.
        return 34000

e = employee()
print("e salary: ",e.get_salary())

e2 = employee()
print("e2 salary: ",e2.get_salary())

print(e2.company)
