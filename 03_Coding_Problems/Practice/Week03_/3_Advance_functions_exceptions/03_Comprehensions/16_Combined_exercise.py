transactions = [
    {"customer": "A", "amount": 5000},
    {"customer": "B", "amount": 15000},
    {"customer": "C", "amount": 25000},
    {"customer": "D", "amount": 8000},
    {"customer": "E", "amount": 30000}
]

expected_output= {
    "B": 16500.0,
    "C": 27500.0,
    "E": 33000.0
}

result={transaction["customer"]: transaction["amount"]*1.1 for transaction in transactions if transaction["amount"]>10000 }
print(result)