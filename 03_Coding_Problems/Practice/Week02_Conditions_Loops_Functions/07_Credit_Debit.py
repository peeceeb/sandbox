transactions = [
    {"account": "A101", "type": "credit", "amount": 5000},
    {"account": "A102", "type": "debit", "amount": 1500},
    {"account": "A101", "type": "debit", "amount": 1000},
    {"account": "A103", "type": "credit", "amount": 3000},
    {"account": "A102", "type": "credit", "amount": 2000}
]

"""
Write a function process_transactions(transactions) that:
- Calculates the net balance change for each account.
- Separates credit and debit totals.
- Returns a dictionary containing the results for each account.
"""


def transaction_processor(transactions):
    result = {}

    for transaction in transactions:
        account = transaction["account"]
        transaction_type = transaction["type"]
        #amount = float(transaction["amount"]) if isinstance(transaction["amount"], (int, float)) else float(transaction["amount"])
        amount = transaction["amount"]

        if isinstance(amount, bool):
            continue

        if isinstance(amount, str):
            try:
                amount = float(amount)
            except ValueError:
                continue
        elif not isinstance(amount, (int, float)):
            continue

        if amount <= 0:
            continue
        

        # Validate transaction type and amount
        if transaction_type not in ("credit", "debit"):
            continue

        if amount <= 0:
            continue

        # Initialize account
        if account not in result:
            result[account] = {
                "credit": 0,
                "debit": 0
            }

        # Process transaction
        if transaction_type == "credit":
            result[account]["credit"] += amount
        else:
            result[account]["debit"] += amount

        # Calculate net balance
        result[account]["net_balance"] = (
            result[account]["credit"] - result[account]["debit"]
        )

    return result


print(transaction_processor(transactions))
