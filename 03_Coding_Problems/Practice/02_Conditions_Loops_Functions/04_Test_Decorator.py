def logger(func):

    def wrapper(name):
        print("Starting")
        func(name)
        print("Completed")

    return wrapper


@logger
def greet(name):
    print("Hello", name)


greet("Rahul")