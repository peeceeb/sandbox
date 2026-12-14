# employees = {
#     "Rahul": {"department": "IT", "salary": 75000},
#     "Amit": {"department": "HR", "salary": 45000},
#     "Priya": {"department": "IT", "salary": 90000},
#     "Neha": {"department": "Finance", "salary": 55000},
#     "Ravi": {"department": "IT", "salary": 65000}
# }

# Expected_Output={
#     "Rahul": {"department": "IT", "salary": 75000},
#     "Priya": {"department": "IT", "salary": 90000},
#     "Ravi": {"department": "IT", "salary": 65000}
# }


# def get_high_salary(employees):
#     Result={}
#     for name, details in employees.items():
#         if details.get("salary")>=60000:
#             Result[name]=details
#     return Result        


# high_salary_details=get_high_salary(employees)
# print(high_salary_details)

