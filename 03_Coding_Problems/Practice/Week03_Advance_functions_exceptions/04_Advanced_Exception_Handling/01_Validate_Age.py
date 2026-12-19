"""
Write a function called validate_age(age).

- Age below 18 raises ValueError.
- Use try-except to catch that error.
- Print the exception message instead of allowing the program to terminate.
"""


def validate_age2(age):

    try: 
        if age<18:
            raise ValueError("Age must be 18 or above")

    except ValueError:
        print("Age must be 18 or above")

    else:
        print("Eligible to register")

    finally:
        print("Done with execution")

print(validate_age2(15))