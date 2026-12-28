class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self,salary):
        if salary>0:
            self.__salary=salary
        else:
             print("Invalid Salary")

    def display_details(self):
        print("Employee Name:",self.name)
        print("Employee Salary:", self.salary)


emp = Employee("Rahul", 50000)

emp.salary = 60000
emp.display_details()

emp.salary = -1000
emp.display_details()
