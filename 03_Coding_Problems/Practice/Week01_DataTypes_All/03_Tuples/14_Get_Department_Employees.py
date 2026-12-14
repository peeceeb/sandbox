employees = (
    ("Rahul", 50000, "IT"),
    ("Amit", 60000, "HR"),
    ("Priya", 75000, "IT"),
    ("Sneha", 80000, "HR")
)


department=""

def get_department_employees(employees, department):
    dept_emp=[]
    for emp in employees:
        if emp[2]==department:
            dept_emp.append(emp[0])

    if not dept_emp:
        return None
    return tuple(dept_emp)
    
print(get_department_employees(employees,department))