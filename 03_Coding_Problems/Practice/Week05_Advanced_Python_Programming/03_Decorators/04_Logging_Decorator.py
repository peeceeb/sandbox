#Logging helps developers debug production applications 
# without adding print statements to every function.

from functools import wraps
def log_execution(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print("Executing function",func.__name__)
        print("Arguments",args,kwargs)
        result=func(*args,**kwargs)
        print("Execution Successful")
        return result
    return wrapper


@log_execution
def calculate_total(price, quantity):
    """Calculating total price*quantity """
    return price * quantity

result = calculate_total(100, 5)
print(result)