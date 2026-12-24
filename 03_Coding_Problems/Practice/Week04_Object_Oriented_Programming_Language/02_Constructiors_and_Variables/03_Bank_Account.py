"""
Next: Day 1 practical challenge
Let's build a small BankAccount class.

Requirements:
1. Store account_holder and balance using __init__().
2. Create a deposit(amount) method that increases the balance.
3. Create a withdraw(amount) method that decreases the balance.
4. Create a display_balance() method.
Create two accounts:
- Rahul: ₹10,000
- Amit: ₹20,000
Perform:
- Rahul deposits ₹5,000.
- Amit withdraws ₹3,000.
- Display both balances.
Try writing the code independently. I'll review it carefully before we move to the Day 1 assessment.
"""

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder=account_holder
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount

    def withdraw(self,amount):
        self.balance-=amount

    def display_balance(self):
        return self.balance


cust1=BankAccount("Rahul",10000)
cust2=BankAccount("Amit",20000)
cust1.deposit(5000)
cust2.withdraw(3000)
bal=cust1.display_balance()
print(bal)