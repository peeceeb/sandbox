from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self,amount):
        pass

    @abstractmethod
    def refund(self,amount):
        pass

    def payment_status(self):
        print("Payments system active")

class UPI(Payment):
    
    def pay(self,amount):
        print(f"Paid {amount} using UPI")


    def refund(self,amount):
            print(f"Refunded {amount} using UPI")
    

class CreditCard(Payment):

    def pay(self,amount):
        print(f"Paid {amount} using Credit Card")

    
    def refund(self,amount):
        print(f"Refunded {amount} using Credit Card")


UPI_mode=UPI()
UPI_mode.pay(5000)
UPI_mode.refund(3000)
UPI_mode.payment_status()


creditcard=CreditCard()
creditcard.pay(5000)
creditcard.refund(3000)
creditcard.payment_status()
