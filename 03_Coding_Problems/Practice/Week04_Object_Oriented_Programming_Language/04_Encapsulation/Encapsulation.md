Let's move to **Week 4 – Day 4: Encapsulation in Python OOP.**

Encapsulation is one of the four fundamental pillars of Object-Oriented Programming (OOP).

It is particularly important when developing real-world applications such as:

- Banking applications
- Employee Management Systems
- Customer Management Systems
- Financial applications
- Enterprise applications

Our objective is not just to understand the syntax but to learn when and why encapsulation is used.

# **1. What is Encapsulation?**

**Encapsulation means combining data and the methods that operate on that data inside a class, while controlling how that data is accessed or modified.**

Let's understand this with a banking example.

Imagine you have a bank account with a balance of ₹50,000.

Should anyone be able to directly change your balance to ₹10,00,000?

Obviously not.

We need restrictions:

- Users should be able to check their balance.
- Users should be able to deposit money.
- Users should be able to withdraw money.
- Users should not be able to set an arbitrary balance without validation.

This is where encapsulation helps.

## **2. Without encapsulation**

Consider this implementation:

```python
class BankAccount:

    def __init__(self, balance):
        self.balance = balance


account = BankAccount(50000)

account.balance = -100000

print(account.balance)
```

Output:

```plaintext
-100000
```

**Problem:** Anyone can directly modify the balance, even with an invalid value.

There is no validation or control.

## **3. Access modifiers in Python**

Python provides naming conventions to indicate the intended accessibility of attributes.

There are three commonly discussed access levels.

**Public**

Accessible

Example: `self.name`

Can be accessed from inside and outside the class.

```python
self.name = "Rahul"
```

**Protected**

Convention

Example: `self._salary`

Intended for internal use and subclasses, but still accessible from outside.

```python
self._salary = 50000
```

**Private**

Name mangling

Example: `self.__balance`

Python applies name mangling to make accidental access harder.

```python
self.__balance = 50000
```

**Important:** Python does not enforce strict private or protected access modifiers like Java. These are naming conventions, and double underscores trigger name mangling.

# **4. Public attributes**

Public attributes can be accessed and modified directly.

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp = Employee("Rahul", 50000)

print(emp.name)

emp.salary = 60000

print(emp.salary)
```

Output:

```plaintext
Rahul
60000
```

Here, both `name` and `salary` are public attributes.

There are no restrictions on direct modification.

# **5. Protected attributes (**`_variable`**)**

A single underscore indicates that an attribute is intended for internal use.

Example:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self._salary = salary


emp = Employee("Rahul", 50000)

print(emp._salary)
```

Output:

```plaintext
50000
```

Notice that Python still allows direct access.

Why use `_salary` then?

It communicates to other developers:

"This attribute is intended for internal use. Avoid accessing it directly unless necessary."

This is a convention, not an access restriction.

# **6. Private attributes (**`__variable`**)**

Now let's understand the important part.

When we use double underscores before an attribute, Python performs **name mangling**.

Example:

```python
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance


account = BankAccount(50000)

print(account.__balance)
```

Output:

```plaintext
AttributeError
```

Why?

Because Python internally transforms:

```python
self.__balance
```

into:

```python
self._BankAccount__balance
```

You can technically access it using:

```python
print(account._BankAccount__balance)
```

But this is not recommended as normal application practice.

The purpose is to prevent accidental access and name conflicts, not to provide absolute security.

# **7. Getters and Setters**

Now comes the practical application of encapsulation.

Suppose we want users to access the bank balance but not modify it without validation.

We can create getter and setter methods.

**Getter:** Retrieves the value.

**Setter:** Updates the value after applying validation.

Example:

```python
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, new_balance):

        if new_balance >= 0:
            self.__balance = new_balance
        else:
            print("Invalid balance")


account = BankAccount(50000)

print(account.get_balance())

account.set_balance(60000)

print(account.get_balance())

account.set_balance(-1000)
```

Output:

```plaintext
50000
60000
Invalid balance
```

Now we have control over how the balance is modified.

Compare:

| Without encapsulation         | With encapsulation      |
| ----------------------------- | ----------------------- |
| Direct attribute modification | Controlled access       |
| No validation                 | Validation possible     |
| Higher risk of invalid state  | Better state management |
| Less control                  | More control            |

# **8. Python Properties –&#x20;**`@property`

Python provides a cleaner way to implement getters and setters using decorators.

Instead of writing:

```python
account.get_balance()
account.set_balance(60000)
```

We can write:

```python
account.balance
account.balance = 60000
```

Let's implement it.

```python
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, new_balance):

        if new_balance >= 0:
            self.__balance = new_balance
        else:
            raise ValueError("Balance cannot be negative")


account = BankAccount(50000)

print(account.balance)

account.balance = 60000

print(account.balance)
```

Output:

```plaintext
50000
60000
```

Let's understand the decorators:

| Syntax            | Purpose                             |
| ----------------- | ----------------------------------- |
| `@property`       | Defines a getter                    |
| `@balance.setter` | Defines a setter                    |
| `self.__balance`  | Stores the actual private attribute |

**Important:** We use `self.__balance` inside the getter and setter, not `self.balance`. Otherwise, we would recursively call the property itself.

# **9. Real-world example – Employee Management System**

Let's combine the concepts.

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, new_salary):

        if new_salary > 0:
            self.__salary = new_salary
        else:
            raise ValueError("Salary must be positive")


emp = Employee("Rahul", 50000)

print(emp.salary)

emp.salary = 60000

print(emp.salary)
```

Here:

- `name` is public.
- `__salary` is private by naming convention and name mangling.
- `@property` provides controlled reading.
- `@salary.setter` provides controlled modification.
- Validation prevents invalid salary values.

This is a practical implementation of encapsulation.

# **10. Day 4 – Complete topic checklist**

| Topic                      | Importance |
| -------------------------- | ---------- |
| Encapsulation fundamentals | High       |
| Public attributes          | High       |
| Protected attributes       | High       |
| Private attributes         | High       |
| Name mangling              | High       |
| Getters and setters        | High       |
| `@property`                | Very high  |
| `@property.setter`         | Very high  |
| Data validation            | Very high  |
| Real-world implementation  | Very high  |

**Estimated completion time:** 3–4 hours, including exercises and revision.

# **11. Practical assessment – Question 1**

Let's start with a simple debugging and prediction exercise.

Consider the following code:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def display(self):
        print(self.name)
        print(self.__salary)


emp = Employee("Rahul", 50000)

print(emp.name)
print(emp.__salary)
emp.display()
```

**Your questions:**

1. Will `print(emp.name)` work?
2. Will `print(emp.__salary)` work?
3. Will `emp.display()` execute successfully?
4. Why can the class access `__salary`, while external code cannot access it using the same attribute name?

Take your time. Explain your reasoning rather than guessing.

We will proceed one exercise at a time, verify your answers, and gradually move towards independent coding problems.