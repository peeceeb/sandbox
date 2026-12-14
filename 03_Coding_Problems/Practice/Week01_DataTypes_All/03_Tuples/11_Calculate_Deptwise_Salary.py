employees = (
    ("Rahul", 50000, "IT"),
    ("Amit", 60000, "HR"),
    ("Priya", 75000, "IT"),
    ("Sneha", 80000, "HR"),
    ("Arun", 45000, "IT")
)


def department_salary_summary(employees):
    IT_Salary=0
    HR_Salary=0

    for emp in employees:
        if emp[2]=="IT":
            IT_Salary+=emp[1]
        elif emp[2]=="HR":
            HR_Salary+=emp[1]
        else:
            print("Unknown Department")
            break

    result=(("IT",IT_Salary),("HR",HR_Salary))
    return result
    

final_result=department_salary_summary(employees)
print(final_result)