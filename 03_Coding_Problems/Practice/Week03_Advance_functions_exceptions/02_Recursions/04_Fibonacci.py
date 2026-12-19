def fibonacci(n):
    if type(n) is not int:
        raise TypeError("Input must be an integer")

    if n < 0:
        raise ValueError("Number cannot be less than 0")

    if n == 0:
        return [0]

    if n == 1:
        return [0, 1]

    lst = fibonacci(n - 1)
    lst.append(lst[-1] + lst[-2])

    return lst


print(fibonacci(50))