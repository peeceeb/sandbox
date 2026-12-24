"""
1. Class variable: bank_name = "SBI"
2. Constructor accepts account_holder and balance.
3. Instance method deposit(amount) increases the account balance.
4. Class method change_bank_name(name) updates the bank name.
5. Static method is_valid_amount(amount) checks whether the amount is greater than zero.
6. Instance method display_details() displays the account holder, balance and bank name.
"""

class BankAccount:
    bank_name="SBI"

    def __init__(self,account_holder, balance):
        self.account_holder=account_holder
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount

    @classmethod
    def change_bank_name(cls,name):
        cls.bank_name=name

    @staticmethod
    def is_valid_amount(amount):
        return amount>0

    def display_details(self):
        print(self.account_holder,self.balance,self.bank_name)


account1=BankAccount("Rahul",10000)
account2=BankAccount("Amit",20000)
account1.deposit(5000)
account1.change_bank_name("HDFC")
print(account1.is_valid_amount(500))
print(account2.is_valid_amount(-100))

account1.display_details()
account2.display_details()


