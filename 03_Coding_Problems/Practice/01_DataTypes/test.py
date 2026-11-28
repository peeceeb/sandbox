"""
class Solution:
   def bonus_approval(self, performance_score,attendance,is_blacklisted):
      if performance_score>=80 and attendance>=90 and not is_blacklisted:
         return "Bonus Approved"
      else:
         return "Bonus Unapproved"
      
performance_score = 85
attendance = 95
is_blacklisted = False
answer=Solution()

response=answer.bonus_approval(performance_score,attendance,is_blacklisted)
print(response)


Employee Name: Prasanna
First Character: P
Last Character: a
First Three Characters: Pra
Last Three Characters: nna
Reversed Name: annasarP
Name Length: 8
"""
"""
Employee_Name="Prasanna"
print(f"First Character:", Employee_Name[0])
print(f"Last Character:", Employee_Name[-1])
print(f"First Three Character:", Employee_Name[0:3])
print(f"Last Three Character:", Employee_Name[3::-1])
print(f"Reversed Name:", Employee_Name[::-1])
print(f"Name Lengths:", len(Employee_Name))


name = "Prasanna"
print(name[-5:-2])

employees = ["Rahul", "Amit", "Priya", "Amit", "Sneha"]

print(employees.count("Amit"))
print(employees.index("Amit"))
"""

def get_employee_codes(employees):
    result=[emp[0] + emp[-1] for emp in employees if len(emp)>4]
    return result

employees = ["Rahul", "Amit", "Priya", "Ankit", "Sneha", "Arun"]

final_result=get_employee_codes(employees)
print(final_result)