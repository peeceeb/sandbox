"""
Requirements:
1. Create a BankAccount class.
2. Initialize a private attribute __balance.
3. Create a @property getter called balance.
4. Create a deposit(amount) method:
   - Amount must be greater than zero.
   - Add the amount to the balance.
5. Create a withdraw(amount) method:
   - Amount must be greater than zero.
   - Amount cannot exceed the available balance.

   
"""

class BankAccount:
    def __init__(self,balance):
        self.__balance=balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
        else:
            raise ValueError("Amount must be greater than 0")
        
    
    def withdraw(self,amount):
        if self.__balance>=amount>0:
            self.__balance-=amount
        else:
            raise ValueError("Invalid withdrawal amount")

account = BankAccount(10000)

account.deposit(5000)
print(account.balance)  # 15000

account.withdraw(3000)
print(account.balance)  # 12000

account.withdraw(20000) # Raises ValueError

