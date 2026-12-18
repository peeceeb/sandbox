def factorial(n):
    if type(n) is not int:
        raise TypeError("Input must be an integer")
    if n<0:
        raise ValueError ("Number cannot be less than 0")
    if n == 0:
        return 1

    return n * factorial(n-1)

print(factorial(-5))
