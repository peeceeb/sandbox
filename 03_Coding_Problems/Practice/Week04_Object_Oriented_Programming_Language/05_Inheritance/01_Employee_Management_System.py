class Employee:
    def __init__(self, **kwargs):
        self.name = kwargs.pop("name")
        self.salary = kwargs.pop("salary")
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

print("Lead_Name",lead.name)
print("Lead_Salary",lead.salary)
print("Programming Language",lead.programming_language)
print("Team_Size",lead.team_size)

lead.display_details()
print(TechLead.mro())