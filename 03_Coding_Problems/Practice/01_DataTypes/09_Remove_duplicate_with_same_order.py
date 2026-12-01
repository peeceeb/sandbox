employees = ["Rahul", "Amit", "Priya", "Amit", "Sneha", "Rahul", "Neha"]

expected_output=["Rahul", "Amit", "Priya", "Sneha", "Neha"]

"""
Write a function that identifies duplicate employee names and returns them in a new list, without repeating a duplicate.

Rules:
- Use a function.
- Use loops and conditions.
- Do not use set().
- Do not use list comprehension.

"""

def dedup_list(employees):
    unique_list=[]

    for emp in employees:
        if emp not in unique_list:
            unique_list.append(emp)
    return unique_list


final_list=dedup_list(employees)
print(final_list)