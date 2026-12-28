"""
Question 6 — Independent coding challenge
Create the following hierarchy:
- Person: stores name.
- Employee(Person): stores employee_id.
- Developer(Employee): stores language.
- Manager(Employee): stores team_size.
- TechLead(Developer, Manager): inherits from both Developer and Manager.
Requirements:
1. Use cooperative multiple inheritance.
2. Use super() in every constructor.
3. Use **kwargs to forward arguments.
4. Create a TechLead object with all five attributes.
5. Print all five attributes.
"""

class Person:
    def __init__(self,name,**kwargs):
        super().__init__(**kwargs)
        self.name=name

class Employee(Person):
    def __init__(self,employee_id,salary,**kwargs):
        super().__init__(**kwargs)
        self.employee_id=employee_id
        self.salary=salary


class Developer(Employee):
    def __init__(self, programming_language, **kwargs):
        super().__init__(**kwargs)
        self.programming_language = programming_language
        

class Manager(Employee):
    def __init__(self, team_size, **kwargs):
        super().__init__(**kwargs)
        self.team_size = team_size
        

class TechLead(Developer, Manager):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)


Emp1 = TechLead(name="Rahul", employee_id=101, salary=50000,
                programming_language="Python", team_size=15)

print(Emp1.name)
print(Emp1.employee_id)
print(Emp1.salary)
print(Emp1.programming_language)
print(Emp1.team_size)
