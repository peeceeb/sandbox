def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print("Starting")
            result = None
            for i in range(n):
                result = func(*args, **kwargs)
                print(result)
            
            print("Completed")
            return result
        return wrapper
        
    return decorator


@repeat(3)
def add(a, b):
    return a + b


result = add(10, 20)
print(result)