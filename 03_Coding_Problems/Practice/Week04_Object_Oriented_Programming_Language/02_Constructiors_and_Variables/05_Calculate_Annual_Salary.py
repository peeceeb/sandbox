"""
Build an Employee class with:
1. Constructor accepting name, salary, and optional bonus (default 0).
2. Store all three as instance variables.
3. Create a method calculate_annual_salary().
Annual salary formula:
(salary+bonus)*12

"""

class Employee:
    def __init__(self,name, salary, bonus=0):
        self.name=name
        self.salary=salary
        self.bonus=bonus

    def calculate_annual_salary(self):
        Annual_Salary=(self.salary+self.bonus)*12
        print(self.name,Annual_Salary)


emp1=Employee("Rahul",50000,5000)
emp1.calculate_annual_salary()

emp2=Employee("Amit",60000)
emp2.calculate_annual_salary()
