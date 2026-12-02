employees = [
    {"name": "Rahul", "department": "IT"},
    {"name": "Amit", "department": "HR"},
    {"name": "Priya", "department": "IT"},
    {"name": "Neha", "department": "Finance"},
    {"name": "Raj", "department": "HR"}
]

expected_output={
    "IT": ["Rahul", "Priya"],
    "HR": ["Amit", "Raj"],
    "Finance": ["Neha"]
}

def group_employees(employees):
    group={}
    emp_it=[]
    emp_hr=[]
    emp_fin=[]

    for employee in employees:
        if employee["department"]=="IT":
            emp_it+=[employee["name"]]
        elif employee["department"]=="HR":
            emp_hr+=[employee["name"]]
        elif employee["department"]=="Finance":
            emp_fin+=[employee["name"]]
        else:
            print(None)
    group["IT"]=emp_it
    group["HR"]=emp_hr
    group["Finance"]=emp_fin
    return group        
        
print(group_employees(employees))