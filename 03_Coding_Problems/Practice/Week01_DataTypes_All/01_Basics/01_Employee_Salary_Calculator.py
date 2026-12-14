employee_name = "Rahul"
basic_salary = "30000"
bonus="5000.5"

basic_salary_num=int(basic_salary)
bonus_num=float(bonus)
total_salary=basic_salary_num + bonus_num
"""
print("Employee Name:", employee_name)
print("Basic Salary:", basic_salary_num)
print("Bonus:", bonus_num)
print("Total Salary", total_salary)



print("\n\nDatatype of Employee_Name:", type(employee_name))
print("Datatype of Basic_Salary:", type(basic_salary_num))
print("Datatype of Bonus:", type(bonus_num))
print("Datatype of Total_Salary", type(total_salary))
"""

employee_name = "Rahul"
performance_score = 85

print(f"Employee Name:", employee_name)
if performance_score>=80:
    bonus_eligible=True
    print(f"Bonus Eligible:", bonus_eligible)
    print("Bonus Approved")
else:
    bonus_eligible=False
    print(f"Bonus Eligible:", bonus_eligible)
    print("Bonus Not Approved")