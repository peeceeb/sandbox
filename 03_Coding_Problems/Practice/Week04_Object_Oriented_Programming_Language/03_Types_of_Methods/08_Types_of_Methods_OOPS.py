class Employee:
    company = "OpenAI"
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    # Instance method
    def display(self):
        print(self.name, self.salary)

    # Class method
    @classmethod
    def get_employee_count(cls):
        return cls.employee_count

    # Static method
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0


emp1 = Employee("Rahul", 50000)

emp1.display()
print(Employee.get_employee_count()) #Can be called using class name
print(Employee.is_valid_salary(50000)) #Can be called using class name
