employees = [
    {"name": "Rahul", "department": "IT"},
    {"name": "Amit", "department": "HR"},
    {"name": "Priya", "department": "IT"},
    {"name": "Neha", "department": "Finance"},
    {"name": "Raj", "department": "HR"}
]

def group_employees(employees):
    group={}
    
    for employee in employees:
        department = employee["department"]

        #Dynamically create list
        if department not in group:
            group[department]=[]

        group[department].append(employee["name"])

    return group       

    
print(group_employees(employees))