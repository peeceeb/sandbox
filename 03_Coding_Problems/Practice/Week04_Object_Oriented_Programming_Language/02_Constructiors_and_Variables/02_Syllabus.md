Let's begin **Week 4 – Day 2: Constructors and Variables in Python OOP.**

Day 1 focused on understanding classes, objects, attributes, methods, and `self`.

Today, we will go deeper into how Python initializes objects, stores data, and manages variables inside classes.

# **Day 2 – Constructors and Variables**

Learning session started

## **Today's learning objectives**

By the end of Day 2, you should be comfortable with:

1. Constructors and `__init__()`.
2. Understanding `self` in depth.
3. Instance variables.
4. Local variables.
5. Class variables.
6. Difference between local, instance, and class variables.
7. How Python resolves variable access.
8. How objects maintain and modify their own state.

Estimated learning time: **3–4 hours**, including coding exercises and assessment.

## **1. Constructors in Python**

A constructor is commonly understood as the method responsible for initializing an object.

In Python, we generally use `__init__()` for this purpose.

Consider:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp1 = Employee("Rahul", 50000)
```

When we create `emp1`, Python automatically calls `__init__()`.

Let's understand the execution:

| Step | What happens                                   |
| ---- | ---------------------------------------------- |
| 1    | Python creates an Employee object.             |
| 2    | Python calls `__init__()` on that object.      |
| 3    | `"Rahul"` is assigned to `name`.               |
| 4    | `50000` is assigned to `salary`.               |
| 5    | `self.name` and `self.salary` are initialized. |

**Important interview distinction:**

Technically, `__new__()` creates the object, while `__init__()` initializes the already-created object. In everyday Python programming, `__init__()` is commonly called the constructor.

### **Types of constructor usage**

**A. No additional arguments**

```python
class Employee:

    def __init__(self):
        self.name = "Rahul"
        self.salary = 50000


emp1 = Employee()
print(emp1.name)
```

Output: `Rahul`

**B. Parameterized initialization**

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Amit", 60000)
```

Each object receives different initialization values.

**C. Default arguments**

```python
class Employee:

    def __init__(self, name, salary=30000):
        self.name = name
        self.salary = salary


emp1 = Employee("Rahul")
emp2 = Employee("Amit", 50000)
```

Output:

```python
print(emp1.salary)  # 30000
print(emp2.salary)  # 50000
```

This is useful when some object attributes have default values.

## **2. Understanding&#x20;**`self`**&#x20;in depth**

`self` is a reference to the current object.

Let's examine:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Amit", 60000)
```

Conceptually, when you execute:

```python
emp1.display()
```

Python passes `emp1` as the first argument.

Equivalent method invocation:

```python
Employee.display(emp1)
```

Similarly:

```python
Employee.display(emp2)
```

Here, `self` refers to `emp2`.

**Important points:**

- `self` is not a Python keyword.
- You can technically use another parameter name, but `self` is the standard convention.
- Instance methods use `self` to access and modify object attributes.
- Each object gets its own reference when an instance method is called.

## **3. Instance variables**

Instance variables are variables that belong to individual objects.

They are generally defined using `self`.

Example:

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

Internally, the objects maintain separate data.

**Employee class**

**Object: emp1**

Instance variables

`name = "Rahul"`

`salary = 50000`

**Object: emp2**

Instance variables

`name = "Amit"`

`salary = 60000`

Both objects belong to the same Employee class, but maintain independent instance data.

### **Updating instance variables**

```python
emp1.salary = 55000

print(emp1.salary)  # 55000
print(emp2.salary)  # 60000
```

Changing one object's instance variable does not change another object's variable.

**Interview question:** Why do we use instance variables?

Answer: To maintain individual object-specific data.

## **4. Local variables**

Local variables are variables created inside a method or function.

They are available only within that function's execution scope.

Example:

```python
class Employee:

    def calculate_bonus(self, salary):

        bonus = salary * 0.10

        return bonus


emp1 = Employee()

print(emp1.calculate_bonus(50000))
```

Output:

```plaintext
5000.0
```

Here:

- `salary` is a method parameter.
- `bonus` is a local variable.
- `self` refers to the current object.

Notice that `bonus` is not automatically stored inside the object.

For example:

```python
print(emp1.bonus)
```

This raises:

```plaintext
AttributeError
```

Why?

Because we never created `self.bonus`.

### **Difference between local and instance variables**

Consider:

```python
class Employee:

    def calculate_bonus(self, salary):

        bonus = salary * 0.10

        self.bonus = bonus

        return bonus
```

Compare:

```python
bonus = salary * 0.10
```

with:

```python
self.bonus = bonus
```

The first creates a local variable.

The second creates an instance variable.

This distinction is extremely important.

## **5. Class variables**

Class variables are variables defined directly inside a class, outside its methods.

They are shared through the class and can be accessed by its objects.

Example:

```python
class Employee:

    company_name = "ABC Technologies"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Amit", 60000)

print(emp1.company_name)
print(emp2.company_name)
```

Output:

```plaintext
ABC Technologies
ABC Technologies
```

Both objects can access the same class variable.

**Employee class**

**Shared class variable**

`company_name = "ABC Technologies"`

**emp1**\
`name = Rahul`

`salary = 50000`

**emp2**\
`name = Amit`

`salary = 60000`

Both objects can access the shared company_name attribute.

### **Changing a class variable**

```python
Employee.company_name = "XYZ Technologies"

print(emp1.company_name)
print(emp2.company_name)
```

Output:

```plaintext
XYZ Technologies
XYZ Technologies
```

Both objects see the updated class variable because neither has its own `company_name` instance attribute.

### **Important: Class variable vs instance variable**

Look at this example:

```python
class Employee:

    company_name = "ABC Technologies"

    def __init__(self, name):
        self.name = name


emp1 = Employee("Rahul")
emp2 = Employee("Amit")

emp1.company_name = "PQR Technologies"

print(emp1.company_name)
print(emp2.company_name)
print(Employee.company_name)
```

Output:

```plaintext
PQR Technologies
ABC Technologies
ABC Technologies
```

Why?

When we execute:

```python
emp1.company_name = "PQR Technologies"
```

Python creates an instance attribute called `company_name` for `emp1`.

It does not modify the class variable.

This is called **attribute shadowing**.

Remember this distinction for interviews.

## **6. Local vs Instance vs Class variables**

This is the most important comparison for Day 2.

| Feature                | Local variable     | Instance variable                    | Class variable         |
| ---------------------- | ------------------ | ------------------------------------ | ---------------------- |
| Defined inside         | Method             | Usually `__init__` or another method | Class body             |
| Associated with        | Function execution | Individual object                    | Class                  |
| Accessed through       | Variable name      | `self.variable`                      | Class name or object   |
| Shared between objects | No                 | No                                   | Yes, when not shadowed |
| Lifetime               | Function execution | Object lifetime                      | Class lifetime         |

### **Combined example**

```python
class Employee:

    company = "ABC"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_bonus(self):
        bonus = self.salary * 0.10
        self.bonus = bonus
        return bonus
```

Here:

- `company` → Class variable.
- `self.name` → Instance variable.
- `self.salary` → Instance variable.
- `bonus` → Local variable.
- `self.bonus` → Instance variable.

Notice that a method can contain both local and instance variables.

## **7. Variable lookup in Python**

Suppose you execute:

```python
emp1.company
```

Python first checks whether `emp1` has an instance attribute named `company`.

If it doesn't, Python checks the class for that attribute.

This is why an object can access class variables without explicitly referencing the class.

However, assignment behaves differently:

```python
emp1.company = "XYZ"
```

This creates or updates an instance attribute rather than modifying the class attribute.

To change the shared class variable, use:

```python
Employee.company = "XYZ"
```

# **Day 2 – Practical assessment**

Now let's test your understanding.

We will follow your usual learning method:

- One question at a time.
- Predict output first.
- Explain your reasoning.
- Then independent coding.
- Finally, debugging and interview questions.

## **Question 1 – Identify the variables**

Study this code:

```python
class Student:

    school = "ABC School"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_result(self):
        bonus = 5
        self.final_marks = self.marks + bonus
        return self.final_marks


s1 = Student("Rahul", 80)
s2 = Student("Amit", 90)

s1.calculate_result()
```

**Your task:** Classify each variable.

**1.&#x20;**`{q.name}`

Local

Instance

Class

**2.&#x20;**`{q.name}`

Local

Instance

Class

**3.&#x20;**`{q.name}`

Local

Instance

Class

**4.&#x20;**`{q.name}`

Local

Instance

Class

**5.&#x20;**`{q.name}`

Local

Instance

Class

**Explain the difference between&#x20;**`bonus`**&#x20;and&#x20;**`self.final_marks`**.**

Submit answers

**Our target:** Master the distinction between local, instance, and class variables before moving to the next topic.

