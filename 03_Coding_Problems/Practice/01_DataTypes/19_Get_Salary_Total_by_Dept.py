employees = {
    "Rahul": {"department": "IT", "salary": 75000},
    "Amit": {"department": "HR", "salary": 45000},
    "Priya": {"department": "IT", "salary": 90000},
    "Neha": {"department": "Finance", "salary": 55000},
    "Ravi": {"department": "IT", "salary": 65000}
}

# def get_department_summary(employees):
#     Result={}
#     IT_salary=0
#     HR_salary=0
#     Finance_salary=0
#     for name, details in employees.items():
#         if details.get("department")=="IT":
#             IT_salary+=details["salary"]
#         elif details.get("department")=="HR":
#             HR_salary+=details["salary"]
#         elif details.get("department")=="Finance":
#             Finance_salary+=details["salary"]
#         else:
#                return None
#         Result["IT"]=IT_salary
#         Result["HR"]=HR_salary
#         Result["Finance"]=Finance_salary
                
#     return Result
# summary=get_department_summary(employees)
# # print(summary)



def get_department_summary(employees):
    result = {}

    for name, details in employees.items():
        department = details["department"]
        salary = details["salary"]

        if department not in result:
            result[department] = 0

        result[department] += salary

    return result


summary = get_department_summary(employees)
print(summary)


get_department_summary2(employees)