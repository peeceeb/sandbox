employee_basic = {
    "emp101": {"name": "Rahul", "department": "IT"},
    "emp102": {"name": "Amit", "department": "HR"},
    "emp103": {"name": "Priya", "department": "Finance"}
}

employee_details = {
    "emp101": {"salary": 80000, "city": "Pune"},
    "emp102": {"salary": 65000},
    "emp104": {"salary": 90000, "city": "Mumbai"}
}

def merge_dicts(employee_basic,employee_details):
    result={}
    for employee_id, details in employee_basic.items():
        if employee_id not in result:
            result[employee_id]=details.copy()
    
    for employee_id, details in employee_details.items():
            if employee_id not in result:
                result[employee_id]=details.copy()
            else:
                 result[employee_id].update(details)
    return result


final_result=merge_dicts(employee_basic,employee_details)
print(final_result)



expected_output={
    "emp101": {
        "name": "Rahul",
        "department": "IT",
        "salary": 80000,
        "city": "Pune"
    },
    "emp102": {
        "name": "Amit",
        "department": "HR",
        "salary": 65000
    },
    "emp103": {
        "name": "Priya",
        "department": "Finance"
    },
    "emp104": {
        "salary": 90000,
        "city": "Mumbai"
    }
} 