def execution_logger(func):
    def wrapper(*args,**kwargs):
        print("Function execution started")
        result = func(*args,**kwargs)
        print("Function execution completed")
        return result
    return wrapper
    


@execution_logger
def calculate_total(price, quantity, discount=0):
    return price * quantity * (1 - discount / 100)

print(calculate_total(100, 5, discount=10))