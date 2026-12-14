employees = (
    # ("Rahul", 50000, "IT", "Pune"),
    # ("Amit", 60000, "HR", "Mumbai"),
    # ("Priya", 75000, "IT", "Pune"),
    # ("Sneha", 80000, "HR", "Bangalore"),
    # ("Arun", 45000, "IT", "Mumbai")
)



def get_pune_it_employees(employees):
    Pune_IT = []

    for name, salary, department, city in employees:
        if department == "IT" and city == "Pune":
            Pune_IT.append((name, salary))

    if not Pune_IT:
        return None

    return tuple(Pune_IT)


Result = get_pune_it_employees(employees)
print(Result)
