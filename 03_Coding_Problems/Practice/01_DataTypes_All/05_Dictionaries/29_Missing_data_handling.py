employees = {
    "emp101": {"name": "Rahul", "salary": 80000, "department": "IT"},
    "emp102": {"name": "Amit", "department": "HR"},
    "emp103": {"name": "Priya", "salary": 90000},
    "emp104": {"name": "Neha"}
}

expected_output = {
    "emp101": {"name": "Rahul", "salary": 80000, "department": "IT"},
    "emp102": {"name": "Amit", "salary": 0, "department": "HR"},
    "emp103": {"name": "Priya", "salary": 90000, "department": "Unassigned"},
    "emp104": {"name": "Neha", "salary": 0, "department": "Unassigned"}
}    

def fill_missing_values(employees):
    result={}
    for employee_id, details in employees.items():
        details["name"]=details.get("name","Unassigned")
        details["salary"]=details.get("salary",0)
        details["department"]=details.get("department","Unassigned")
        result[employee_id]=details
    return result


final_result=fill_missing_values(employees)
print(final_result)