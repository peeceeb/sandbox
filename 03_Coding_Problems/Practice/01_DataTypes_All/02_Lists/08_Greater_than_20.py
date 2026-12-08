numbers = [10, 15, 20, 25, 30, 35, 40]

"""
Write a function that returns a new list containing only numbers greater than 20, while leaving the original list unchanged.

Use a loop, condition and append().
"""

def retrieval(numbers):
    result=[num for num in numbers.copy() if num> 20]
    return result

Result=retrieval(numbers)
print(Result)