employee_basic = {
    101: {"name": "Rahul", "department": "IT"},
    102: {"name": "Amit", "department": "HR"},
    103: {"name": "Priya", "department": "IT"}
}

employee_salary = {
    101: {"salary": 80000},
    102: {"salary": 65000},
    103: {"salary": 90000}
}

expected_output = {
    101: {"name": "Rahul", "department": "IT", "salary": 80000},
    102: {"name": "Amit", "department": "HR", "salary": 65000},
    103: {"name": "Priya", "department": "IT", "salary": 90000}
}





def combine_records(employee_basic, employee_salary):
    output={}
    for employee_id, details in employee_basic.items():
        if employee_id not in output:
            output[employee_id]=details.copy()

    for employee_id, details in employee_salary.items():
            if employee_id in output:
                output[employee_id]["salary"]=details["salary"]

    return output

result=combine_records(employee_basic,employee_salary)
print(result)