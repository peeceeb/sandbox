Let's conduct a detailed revision of **Week 4 – Day 1: Classes and Objects**.

You completed Day 1 with a **10/10 assessment**. Your final coding exercise was the `Product` class, where you implemented a constructor, instance methods, and multiple objects.

I want to revise the concepts from fundamentals to practical implementation so that you can confidently use OOP in Python projects and interviews.

# **Day 1 – Classes and Objects**

## **1. What is Object-Oriented Programming (OOP)?**

OOP is a programming approach where we organize code using **classes and objects**.

Think about an Employee Management System.

An employee has:

- Name
- Employee ID
- Salary
- Department

An employee can also perform actions:

- Display employee details
- Calculate salary
- Update salary

In OOP, we combine these data attributes and associated behaviours into a class.

## **2. What is a class?**

A class is a blueprint or template used to create objects.

Example:

```python
class Employee:

    def display(self):
        print("Employee details")
```

Here:

- `class` is the keyword.
- `Employee` is the class name.
- `display()` is a method.
- `self` refers to the current object.

Creating a class does not automatically create an employee object.

## **3. What is an object?**

An object is an instance of a class.

```python
class Employee:

    def display(self):
        print("Employee details")


emp1 = Employee()
emp2 = Employee()

emp1.display()
emp2.display()
```

Here:

- `Employee` is the class.
- `emp1` is the first object.
- `emp2` is the second object.

[Part 1:Building Software Like You Build a House: Python OOP Explained | by Laya Myadam | Medium](https://images.openai.com/static-rsc-4/GVXEiRaJTwgVyqjqMKfAc9Ya996tZ7Fys4A9sAO_UHher_oqq_o0sC6VvZm-0cHlnaFouNAb9NiijnjcSv4ax0uodpI65mxD_ADv-yFa9pNTNeJbBb5iS1bt1I8kQ242_hSU6hVR4YhriEjMEzL6YkHda08B9gX9l_ooWKZVDvc?purpose=inline)

[medium.com](https://medium.com/%40layamyadam8/building-software-like-you-build-a-house-python-oop-explained-6829aea18599?utm_source=chatgpt.com)

**Important distinction:**

| Class                          | Object                     |
| ------------------------------ | -------------------------- |
| Blueprint                      | Actual instance            |
| Defines structure              | Uses the structure         |
| Employee                       | emp1, emp2                 |
| Defines attributes and methods | Has its own instance state |

## **4. What are attributes?**

Attributes are variables associated with an object or class.

Consider:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Amit", 60000)

print(emp1.name)
print(emp2.name)
```

Output:

```plaintext
Rahul
Amit
```

Here:

- `name` is an attribute.
- `salary` is an attribute.
- `self.name` stores the name in the current object.
- `self.salary` stores the salary in the current object.

Each object maintains its own instance attributes.

## **5. What is&#x20;**`__init__()`**?**

`__init__()` is a special method that Python automatically calls when an object is initialized.

It is commonly called a constructor in Python learning.

Example:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp1 = Employee("Rahul", 50000)
```

When Python executes:

```python
emp1 = Employee("Rahul", 50000)
```

The following happens conceptually:

1. Python creates a new Employee object.
2. Python calls `__init__()` for that object.
3. `"Rahul"` is passed to `name`.
4. `50000` is passed to `salary`.
5. `self.name` and `self.salary` are initialized.

You don't need to call `__init__()` manually.

## **6. Understanding&#x20;**`self`

This is one of the most important concepts in OOP.

`self` represents the current object.

Consider:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Amit", 60000)

emp1.display()
emp2.display()
```

Output:

```plaintext
Rahul 50000
Amit 60000
```

When you execute:

```python
emp1.display()
```

Python internally passes `emp1` as the first argument to the method.

Conceptually:

```python
Employee.display(emp1)
```

Similarly:

```python
Employee.display(emp2)
```

**Remember:** `self` allows methods to access the attributes belonging to the current object.

## **7. What are methods?**

Methods are functions defined inside a class.

We covered instance methods in Day 1.

Example:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(self.name, self.salary)

    def update_salary(self, new_salary):
        self.salary = new_salary


emp1 = Employee("Rahul", 50000)

emp1.display_details()

emp1.update_salary(60000)

emp1.display_details()
```

Output:

```plaintext
Rahul 50000
Rahul 60000
```

Notice that `update_salary()` modifies the object's existing attribute.

## **8. Multiple objects and independent data**

This was an important practical concept in your Day 1 exercises.

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def update_salary(self, salary):
        self.salary = salary


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Amit", 60000)

emp1.update_salary(55000)

print(emp1.salary)
print(emp2.salary)
```

Output:

```plaintext
55000
60000
```

Why?

Because each object has its own instance attributes.

Updating Rahul's salary does not automatically change Amit's salary.

## **9. Return values and method reuse**

We also practised returning calculated values from methods.

Your Product class exercise demonstrated this.

```python
class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        total = self.price * self.quantity
        return total

    def display_product(self):
        print(self.name, self.calculate_total())


item1 = Product("Laptop", 50000, 2)
item2 = Product("Mouse", 500, 3)

item1.display_product()
item2.display_product()
```

Output:

```plaintext
Laptop 100000
Mouse 1500
```

Important learning:

- `calculate_total()` calculates and returns a value.
- `display_product()` reuses `calculate_total()`.
- We avoid duplicating calculation logic.

This is an important software engineering practice: **code reusability**.

# **10. Complete Day 1 concept summary**

| Concept                | What you learned                | Status |
| ---------------------- | ------------------------------- | ------ |
| Class                  | Blueprint for objects           | High   |
| Object                 | Instance of a class             | High   |
| Attributes             | Data belonging to objects       | High   |
| Methods                | Functions inside classes        | High   |
| `self`                 | Reference to current object     | High   |
| `__init__()`           | Object initialization           | High   |
| Multiple objects       | Independent instance data       | High   |
| Attribute modification | Updating object state           | High   |
| Return values          | Returning calculated results    | High   |
| Method reuse           | Calling one method from another | High   |

Day 1 completed – 10/10

# **11. Final revision assessment**

Let's check whether you can apply these concepts without looking at the previous examples.

We will do five questions, one at a time, just like an interview.

**Question 1 – Predict the output**

```python
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def update_marks(self, marks):
        self.marks = marks

    def display(self):
        print(self.name, self.marks)


s1 = Student("Rahul", 80)
s2 = Student("Amit", 90)

s1.update_marks(95)

s1.display()
s2.display()
```

What will be the output?

A. Rahul 95, Amit 90

B. Rahul 95, Amit 95

C. Rahul 80, Amit 90

D. AttributeError

**Explain why.**

Submit

We will use your answers to validate your Day 1 understanding before proceeding further.