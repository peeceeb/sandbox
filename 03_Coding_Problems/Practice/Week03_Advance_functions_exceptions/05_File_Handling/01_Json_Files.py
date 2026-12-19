import json

def add_employee():

    with open("employees.json","r") as file:
        employees=json.load(file)

    
    new_employee = [{
    "name": "Rahul",
    "department": "IT",
    "salary": 75000
    }]
        
    employees.append(new_employee)

    with open("employee.json", "r") as file:
        json.dump(employees,file,indent=4)   

    return None