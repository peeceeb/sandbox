# Approach 1: Object attributes
# Where is data stored: Inside the object (self.name) Method parameters


class Student:

    def display_details(self):
        print(self.name)
        print(self.marks)

student1=Student()
student1.name="Rahul"
student1.marks=95

student2=Student()
student2.name="Amit"
student2.marks=25

student1.display_details()
student2.display_details()

    