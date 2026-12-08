"""
Your task: Write a function that calculates the total salary of IT employees and HR employees separately.
IT: 165000
HR: 140000
"""

employees = [
    ["Rahul", 50000, "IT"],
    ["Amit", 60000, "HR"],
    ["Priya", 70000, "IT"],
    ["Sneha", 80000, "HR"],
    ["Arun", 45000, "IT"]
]

def total_salary(employees):
    IT_Salary=0
    HR_Salary=0
    for emp in employees:
        if emp[2]=="IT":
            IT_Salary+=emp[1]
        elif emp[2]=="HR":
            HR_Salary+=emp[1]

    IT_total=["IT",IT_Salary]
    HR_total=["HR",HR_Salary]
    result=[IT_total,HR_total]
    return result
Final_Result=total_salary(employees)
print(Final_Result)
