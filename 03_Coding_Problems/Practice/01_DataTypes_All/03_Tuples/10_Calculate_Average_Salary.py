employees = (
    # ("Rahul", 50000, "IT"),
    # ("Amit", 60000, "HR"),
    # ("Priya", 75000, "Finance"),
    # ("Sneha", 80000, "IT"),
    # ("Arun", 45000, "HR")
)

def calculate_average(employees):
    Total_salary=0
    Count=0
    for emp in employees:
        Total_salary+=emp[1]
        Count+=1
    if Count!=0:
        return Total_salary/Count
    else:
        return "No records found"    


print(calculate_average(employees))