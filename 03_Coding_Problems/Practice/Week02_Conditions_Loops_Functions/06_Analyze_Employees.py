employees = {
    "Rahul": {"department": "IT", "salary": 80000, "rating": 4},
    "Amit": {"department": "HR", "salary": 60000, "rating": 3},
    "Priya": {"department": "IT", "salary": 90000, "rating": 5},
    "Neha": {"department": "Finance", "salary": 70000, "rating": 4},
    "Karan": {"department": "HR", "salary": 55000, "rating": 2}
}

expected_output={
    
    "high_performers": ["Rahul", "Priya", "Neha"],
    "count": 3,
    "average_salary": 80000.0

}

def analyze_employees(employees):
    Result={}
    high_performers=[]
    count=0
    total_salary=0
    for name, details in employees.items():
        if details["rating"]>=4:
            high_performers.append(name)
            count+=1
            total_salary+=details["salary"]
    average_salary=total_salary/count
    Result["high_performer"]=high_performers
    Result["count"]=count
    Result["average_salary"]=average_salary
    return Result

analyze_employees(employees)



            









print(analyze_employees(employees))