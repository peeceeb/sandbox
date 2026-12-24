"""
Question 5 of 5 – Independent Coding
Create a Student class with the following requirements:
1. Class variable: school_name = "ABC School".
2. Constructor accepts name and marks.
3. Instance method update_marks(new_marks) updates an individual student's marks.
4. Class method change_school_name(name) changes the school name for all students.
5. Static method is_passed(marks) returns True if marks are at least 40, otherwise False.
6. Instance method display_details() prints student name, marks and school name.
Create two objects:
- Rahul: 75 marks.
- Amit: 35 marks.
Perform these operations:
- Update Rahul's marks to 85.
- Change school name to "XYZ School".
- Check whether Rahul and Amit passed.
- Display both students' details.
"""

class Student:
    school_name="ABC School"

    def __init__(self,name, marks):
        self.name=name
        self.marks=marks

    def update_marks(self,new_marks):
        self.marks=new_marks

    @classmethod
    def change_school_name(cls,name):
        cls.school_name=name

    @staticmethod
    def is_passed(marks):
        return marks>=40

    def display_details(self):
        print(f"Student Name:",self.name,
              f"\nMark:",self.marks,
              f"\nSchool Name:", Student.school_name)


student1=Student("Rahul",75)
student2=Student("Amit",35)
student1.update_marks(85)
Student.change_school_name("XYZ School")
print(student1.is_passed(student1.marks))
print(student2.is_passed(student2.marks))
student1.display_details()
student2.display_details()        