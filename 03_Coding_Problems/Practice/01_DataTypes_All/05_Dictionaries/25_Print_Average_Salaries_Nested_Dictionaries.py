employees = {
    "Rahul": {"department": "IT", "salary": 75000},
    "Amit": {"department": "HR", "salary": 50000},
    "Priya": {"department": "IT", "salary": 85000},
    "Neha": {"department": "HR", "salary": 60000},
    "Raj": {"department": "Finance", "salary": 90000}
}


def calculate_average(employees):
    result = {}

    for name, details in employees.items():
        department = details["department"]
        salary = details["salary"]

        # Create a nested dictionary for a new department
        if department not in result:
            result[department] = {
                "total_salary": 0,
                "count": 0
            }

        # Update the department's information
        result[department]["total_salary"] += salary
        result[department]["count"] += 1

    # Calculate average salary
    average_salary = {}

    for department, details in result.items():
        average_salary[department] = (
            details["total_salary"] / details["count"]
        )

    return average_salary


print(calculate_average(employees))
