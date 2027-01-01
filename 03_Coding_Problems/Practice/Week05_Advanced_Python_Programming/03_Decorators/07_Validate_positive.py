
from functools import wraps

def validate_positive(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for arg in (*args, *kwargs.values()):
            if not isinstance(arg, (int, float)) or arg <= 0:
                raise ValueError("Arguments must be positive")
        return func(*args, **kwargs)
    return wrapper

@validate_positive
def calculate_product(a, b):
    return a * b

#print(calculate_product(10, 5))  # 50
#print(calculate_product(10, -5)) # ValueError
print(calculate_product(10, 5.5))