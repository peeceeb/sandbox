#Approach 2: Method parameters
# Where is data stored: Temporarily passed during method calls


class Student:

    def display_details(self,name,marks):
        print(name)
        print(marks)

student1=Student()

student2=Student()

student1.display_details("Rahul",80)
student2.display_details("Amit",30)
    