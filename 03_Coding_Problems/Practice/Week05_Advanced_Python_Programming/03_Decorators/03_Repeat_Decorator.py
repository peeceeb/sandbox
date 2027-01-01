from functools import wraps

def repeat(times):                 # Outer function
    def decorator(func):
        @wraps(func)           # Middle function
        def wrapper(*args, **kwargs):  # Inner function
            for _ in range(times):
                func(*args, **kwargs)

        return wrapper
    return decorator


@repeat(times=5)
def greet(name):
    print(f"Hello {name}")

name="Rahul"
greet(name)