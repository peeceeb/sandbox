class InsufficientBalanceError(Exception):
    pass

def process_payment(amount,balance):

    # Validate data type
    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        raise TypeError("Invalid datatype submitted")
    
    # Validate positive amount
    if amount==0 or amount<=0:
        raise ValueError("Value must be a positive integer")
    
    # Validate available balance
    if amount>balance:
        raise InsufficientBalanceError("Insufficient Balance")

    return balance-amount

transactions = [
    (1500, 5000),
    (6000, 5000),
    (-100, 5000),
    ("amount", 5000)
]

for amount, balance in transactions:
    try:
        remaining_balance = process_payment(amount, balance)

    except TypeError as e:
        print("Error",e)

    except ValueError as e:
            print("Error",e)

    except InsufficientBalanceError as e:
            print("Error",e)

    else: 
        print("Amount Debited from Balance")
        print("Remaining balance", remaining_balance)

    finally:
        print("Finished Processing")
        print("-" * 30)
                

