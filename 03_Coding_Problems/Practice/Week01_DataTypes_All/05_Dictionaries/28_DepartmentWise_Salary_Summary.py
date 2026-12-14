employees = {
    "emp101": {"name": "Rahul", "department": "IT", "salary": 80000},
    "emp102": {"name": "Amit", "department": "HR", "salary": 65000},
    "emp104": {"name": "Neha", "department": "Finance", "salary": 70000},
    "emp103": {"name": "Priya", "department": "IT"},
    "emp105": {"name": "Raj", "department": "HR", "salary": 75000}
}

expected_output = {
    "IT": {"total_salary": 170000, "count": 2},
    "HR": {"total_salary": 140000, "count": 2},
    "Finance": {"total_salary": 70000, "count": 1}
}

def get_department_summary(employees):

    result={}

    for employee_id, details in employees.items():
        department=details["department"]
        if department not in result:
            result[department]={"total_salary":0, "count":0}
        result[department]["total_salary"]+=details.get("salary",0)
        result[department]["count"]+=1
    return result


Final_result=get_department_summary(employees)

print(Final_result)