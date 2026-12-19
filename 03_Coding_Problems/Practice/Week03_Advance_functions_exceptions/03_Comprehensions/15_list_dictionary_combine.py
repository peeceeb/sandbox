employees = [
    {"name": "Rahul", "salary": 50000, "department": "IT"},
    {"name": "Amit", "salary": 75000, "department": "HR"},
    {"name": "Priya", "salary": 90000, "department": "IT"},
    {"name": "Neha", "salary": 45000, "department": "Finance"}
]

expected_output={
    "Rahul": 50000,
    "Priya": 90000
}

result= { details["name"]:details["salary"] for details in employees if details["department"]=="IT" }
print(result)