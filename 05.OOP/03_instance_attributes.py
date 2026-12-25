# Each object has its own name and salary.

class Employee:

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

emp1 = Employee("Ram",30000)
emp2 = Employee("Aasish",500000)

print(emp1.name,emp1.salary)
print(emp2.name,emp2.salary)

emp1.salary = 1
print(emp1.name,emp1.salary)



