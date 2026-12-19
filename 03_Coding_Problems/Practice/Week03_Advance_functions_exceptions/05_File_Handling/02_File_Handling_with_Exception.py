import json

def add_employee():

    try:
        with open("employees.json", "r") as file:
            employees = json.load(file)

    except FileNotFoundError:
        employees = []

    new_employee = {
        "name": "Priya",
        "department": "IT",
        "salary": 85000
    }

    employees.append(new_employee)

    with open("employees.json", "w") as file:
        json.dump(employees, file, indent=4)

    return employees