employees = {
    "E101": {
        "name": "Rahul",
        "department": "IT",
        "salary": 75000
    },
    "E102": {
        "name": "Amit",
        "department": "HR",
        "salary": 60000
    },
    "E103": {
        "name": "Priya",
        "department": "IT",
        "salary": 85000
    }
}

"""
Expected Output
E101
name: Rahul
department: IT
salary: 75000

E102
name: Amit
department: HR
salary: 60000

E103
name: Priya
department: IT
salary: 85000

"""

def display_employees(employees):
    for empid, details in employees.items():
        print(empid)
        print("name:",details["name"])
        print("department:",details["department"])
        print("salary:",details["salary"])

display_employees(employees)