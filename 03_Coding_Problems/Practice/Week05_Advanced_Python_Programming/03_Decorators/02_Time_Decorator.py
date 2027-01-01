import time
from functools import wraps

def execution_timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start=time.perf_counter()

        result=func(*args,**kwargs)

        end=time.perf_counter()
        
        print("Time lapsed",end-start)

        return result

    return wrapper

@execution_timer
def calculate_total(price, quantity):
    time.sleep(2)
    return price * quantity

print(calculate_total(100, 5))