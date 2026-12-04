employees = {
    "Rahul": "IT",
    "Amit": "HR",
    "Priya": "IT",
    None: "Finance",
    "Raj": "HR"
}

expected_output = {
    "IT": ["Rahul", "Priya"],
    "HR": ["Amit", "Raj"],
    "Finance": ["Neha"]
}


def reverse_dictionary(employees):
    output={}

    for name, dept in employees.items():

        if dept not in output:
            output[dept]=[name]
        else:
            output[dept]+=[name]

    return(output)

print(reverse_dictionary(employees))