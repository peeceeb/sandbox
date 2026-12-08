employees = {
    "Rahul": {"department": "IT", "salary": 75000},
    "Amit": {"department": "HR", "salary": 50000},
    "Priya": {"department": "IT", "salary": 85000},
    "Neha": {"department": "HR", "salary": 60000},
    "Raj": {"department": "Finance", "salary": 90000}
}

Result={}
def calculate_average(employees):
    for name,details in employees.items():
        
        department=details["department"]
        salary=details["salary"]

        if department not in Result:
            Result[department]={
                "total_salary":0,
                "total_count":0
            }

        Result[department]["total_salary"]+=salary
        Result[department]["total_count"]+=1

    average_salary = {}
    
    for department, details in Result.items():
        average_salary[department] = (
            details["total_salary"] / details["total_count"]
        )

    return average_salary

    





print(calculate_average(employees))