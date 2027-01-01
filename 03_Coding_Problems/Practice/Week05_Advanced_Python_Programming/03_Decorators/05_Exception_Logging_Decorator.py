from functools import wraps
def log_execution(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
       
            print("Executing function",func.__name__)
            print("Arguments",args,kwargs)
            try:
                result=func(*args,**kwargs)
                print("Execution Successful")
            except Exception as Exc:
                 print("Execution", Exc)
                 raise 

            return result
       
    return wrapper


@log_execution
def divide(a, b):
    return a / b

#print(divide(10, 2))
print(divide(10, 0))