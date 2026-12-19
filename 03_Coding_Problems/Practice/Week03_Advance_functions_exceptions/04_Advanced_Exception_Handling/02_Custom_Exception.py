"""
Exercise 1
Create a custom exception called InvalidSalaryError.

Write a function validate_salary(salary) with these requirements:
1. If salary is less than or equal to zero, raise InvalidSalaryError.
2. Otherwise, print "Valid salary"
"""

class InvalidSalaryError(Exception):
    pass


def validate_salary(salary):
    
    try:
        if salary<=0:
            raise InvalidSalaryError("This should be positive number")

    except InvalidSalaryError as exc:
        print(exc)

    else:
        print("Salary validated")
    
    finally:
        print("Done with execution")

validate_salary(-20)