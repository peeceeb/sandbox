employees = {
    "Rahul": {"department": "IT", "salary": 75000},
    "Amit": {"department": "HR", "salary": 50000},
    "Priya": {"department": "IT", "salary": 85000},
    "Neha": {"department": "HR", "salary": 60000},
    "Raj": {"department": "Finance", "salary": 90000}
}

def get_department_summary(employees):
    total_salary = {}
    employee_count = {}

    for name, details in employees.items():

        department = details["department"]
        salary = details["salary"]

        if department not in total_salary:
            total_salary[department] = 0
            employee_count[department] = 0


        total_salary[department] += salary
        employee_count[department] += 1

    
    average_salary= {}

    for department in total_salary:
        average_salary[department]=total_salary[department]/employee_count[department]
    return average_salary

summary = get_department_summary(employees)
print(summary)