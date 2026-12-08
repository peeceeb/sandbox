employees = {
    "Rahul": {"department": "IT", "salary": 75000},
    "Amit": {"department": "HR", "salary": 45000},
    "Priya": {"department": "IT", "salary": 90000},
    "Neha": {"department": "Finance", "salary": 55000},
    "Ravi": {"department": "IT", "salary": 65000}
}


def get_it_employeee(employees):
    IT_employees={}
    for name, details in employees.items():
        if details.get("department")=="IT":
            IT_employees[name]=details
    return IT_employees        


IT_details=get_it_employeee(employees)
print(IT_details)