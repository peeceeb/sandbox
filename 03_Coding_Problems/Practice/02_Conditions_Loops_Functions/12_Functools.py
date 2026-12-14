from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting")
        result=func(*args,**kwargs)
        print("Ending")
        return result
    return wrapper

@logger
def divide(a, b):
    """Divide two numbers."""
    return a / b

result = divide(20, 4)
print(result)

print(divide.__name__)
print(divide.__doc__)
