employees = {
    "Rahul": 50000,
    "Amit": 65000,
    "Priya": 80000,
    "Neha": 45000
}

expected_output={
    "Amit": 65000,
    "Priya": 80000
}

result={key:val for key,val in employees.items() if val>50000}
print(result)
