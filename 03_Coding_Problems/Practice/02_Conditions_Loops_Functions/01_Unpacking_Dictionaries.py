employees = {
    "Rahul": ["Python", "SQL", "AWS"],
    "Amit": ["Python", "Java"],
    "Priya": ["SQL", "Python", "Docker"]
}

def unpack_employees_skill(employees):
    for name, skills in employees.items():
        print(name)
        for skill in skills:
            print(skill)
            


unpack_employees_skill(employees)