class Employee:
    def __init__(self, name,salary,**kwargs):
        self.name = name
        self.salary = salary
        super().__init__(**kwargs)

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Developer(Employee):
    def __init__(self, programming_language, **kwargs):
        self.programming_language = programming_language
        super().__init__(**kwargs)


class Manager(Employee):
    def __init__(self, team_size, **kwargs):
        self.team_size = team_size
        super().__init__(**kwargs)


class TechLead(Developer, Manager):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)


lead = TechLead(
    name="Rahul",
    salary=150000,
    programming_language="Python",
    team_size=10
)

print(lead.name)
print(lead.salary)
print(lead.programming_language)
print(lead.team_size)

lead.lead_team()