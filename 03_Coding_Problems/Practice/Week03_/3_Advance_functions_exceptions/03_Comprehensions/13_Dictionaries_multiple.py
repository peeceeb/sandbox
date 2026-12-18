employees = {
    "Rahul": 50000,
    "Amit": 65000,
    "Priya": 80000,
    "Neha": 45000
}

"""
Create a new dictionary where:
- Salary greater than or equal to 65000 → increase by 10%.
- Salary below 65000 → increase by 5%.
Expected output:
"""

Expected_output={
    "Rahul": 52500,
    "Amit": 71500,
    "Priya": 88000,
    "Neha": 47250
}




result={ 
   key: val * 1.1 if val >=65000 else val*1.05
   for key,val in employees.items()
   }

print(result)