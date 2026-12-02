employees = [
    ["Rahul", "Python", "SQL", "AWS"],
    ["Amit", "Java", "Python", "Docker"],
    ["Priya", "Python", "SQL", "Docker"]
]


def unique_skills(employees):
    all_skills=[]
    for employee in employees:
        for item in employee[1:5]:
            all_skills.append(item)
    return set(all_skills)
Final_skills=unique_skills(employees)
print(Final_skills)