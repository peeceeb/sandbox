Let's move to **Week 4 – Day 3: Types of Methods in Python OOP.**

Today we will study three important types of methods:

1. Instance methods
2. Class methods (`@classmethod`)
3. Static methods (`@staticmethod`)

These are frequently asked in Python interviews and are important when designing real-world applications.

One note: We haven't formally marked Day 2 as completed, so we can revisit any gaps in variables and constructors as they arise. Let's proceed with Day 3.

# **Day 3 – Types of Methods**

**Today's roadmap**

1. **Instance methods**

   Start here
   - `self`
   - Accessing instance variables
   - Modifying object state
2. **Class methods**
   - `@classmethod`
   - `cls`
   - Accessing and modifying class variables
3. **Static methods**
   - `@staticmethod`
   - Independent utility methods
   - When to use them
4. **Comparison and practical implementation**
   - Differences between all three
   - Real-world Employee Management System
   - Debugging and interview questions

## **1. Instance methods**

### **What is an instance method?**

An instance method is a function defined inside a class that operates on an individual object.

It uses `self` as its first parameter.

Consider an Employee Management System.

Every employee has:

- Name
- Salary
- Department

Every employee can:

- Display their details.
- Update their salary.
- Calculate their bonus.

Let's implement this.

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Instance method
    def display_details(self):
        print(self.name, self.salary)

    # Instance method
    def update_salary(self, new_salary):
        self.salary = new_salary

    # Instance method
    def calculate_bonus(self):
        return self.salary * 0.10


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Amit", 60000)

emp1.display_details()

emp1.update_salary(55000)

print(emp1.calculate_bonus())
```

Output:

```plaintext
Rahul 50000
5500.0
```

### **Why do we use instance methods?**

Notice this line:

```python
self.salary = new_salary
```

Here, we are modifying the salary of the particular object that called the method.

For example:

```python
emp1.update_salary(55000)
```

Only Rahul's salary changes.

Amit's salary remains unchanged.

### **How does Python execute instance methods?**

When you write:

```python
emp1.display_details()
```

Python internally passes the object as the first argument:

```python
Employee.display_details(emp1)
```

Therefore, `self` refers to `emp1`.

Similarly:

```python
emp2.display_details()
```

Here, `self` refers to `emp2`.

### **Important points for interviews**

- Instance methods use `self`.
- They can access instance variables.
- They can modify instance variables.
- They can also access class variables through the object or class.

## **2. Test your understanding – Instance methods**

Consider this code:

```python
class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def display_balance(self):
        return self.balance


account1 = BankAccount("Rahul", 10000)
account2 = BankAccount("Amit", 20000)

account1.deposit(5000)
account2.withdraw(3000)

print(account1.display_balance())
print(account2.display_balance())
```

**Question 1:** What will be the output?

**Question 2:** Why does depositing money into `account1` not change `account2`'s balance?

Reply with your answers and reasoning.

We'll evaluate them before moving to class methods. I want you to understand each concept thoroughly rather than rush through all three.&#x20;