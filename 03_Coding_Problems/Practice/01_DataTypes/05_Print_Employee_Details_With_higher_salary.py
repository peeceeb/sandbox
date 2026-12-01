employees = [
    ["Rahul", 50000, "IT"],
    ["Amit", 60000, "HR"],
    ["Priya", 75000, "IT"],
    ["Sneha", 80000, "HR"],
    ["Arun", 45000, "IT"],
    ["Neha", 90000, "Finance"]
]

expected_output=[
    ["Priya", 75000, "IT"],
    ["Sneha", 80000, "HR"],
    ["Neha", 90000, "Finance"]
]

"""
Rules:
- Use a function.
- Use a loop and an if condition.
- Use append().
- Do not use list comprehension.
"""


def extract_output(employees):
    output=[]
    for employee in employees:
        if employee[1]>60000:
            output.append(employee[0])
    return output

final_output=extract_output(employees)
print(final_output)
