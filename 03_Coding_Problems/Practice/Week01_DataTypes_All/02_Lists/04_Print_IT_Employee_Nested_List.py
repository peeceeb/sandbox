departments = [
    ["IT", ["Rahul", "Priya", "Arun"]],
    ["HR", ["Amit", "Sneha"]],
    ["Finance", ["Neha", "Karan"]]
]


def print_IT_Employees(departments):
    for department in departments:
        if department[0]=="IT":
            for employee in department[1]:
                print(employee)

print_IT_Employees(departments)