class InsufficientBalanceError(Exception):
    pass


def withdraw(balance,amount):
    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance")
    
    if amount <= 0:
        raise ValueError("Amount must be positive")
    
    return balance - amount

try:
    print(withdraw(5000,6000))

except ValueError as e:
    print("Error",e)

except InsufficientBalanceError as e:
    print("Error",e)

print("Transaction Completed")
