employees = [
    ["Rahul", 50000, "IT"],
    ["Amit", 60000, "HR"],
    ["Priya", 70000, "Finance"],
    ["Sneha", 80000, "IT"]
]
def retrive_IT_employees(employees):
    IT_Employee_Salaries=[emp[:2] for emp in employees if emp[2]=="IT"]
    return IT_Employee_Salaries


print(retrive_IT_employees(employees))


employees = [
    ["Rahul", 50000, "IT"],
    ["Amit", 60000, "HR"],
    ["Priya", 70000, "Finance"],
    ["Sneha", 80000, "IT"]
]


def retrieve_it_employees(employees):
    it_employee_salaries = [
        emp[:2] for emp in employees if emp[2] == "IT"
    ]
    return it_employee_salaries


result = retrieve_it_employees(employees)
print(result)
