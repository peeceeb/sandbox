class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder=account_holder
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount

    def withdraw(self,amount):
        self.balance-=amount

    def display_balance(self):
        return self.balance


cust1=BankAccount("Rahul",10000)
cust2=BankAccount("Amit")
cust1.deposit(2000)
cust2.deposit(5000)
print(cust1.account_holder,cust1.display_balance())
print(cust2.account_holder,cust2.display_balance())