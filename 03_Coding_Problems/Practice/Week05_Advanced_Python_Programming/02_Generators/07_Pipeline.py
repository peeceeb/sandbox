numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def filter_even(numbers):
    for num in numbers:
        if num % 2 == 0:
            yield num

def square_numbers(numbers):
    for num in numbers:
        yield num ** 2

def filter_greater_than_20(numbers):
    for num in numbers:
        if num > 20:
            yield num

pipeline = filter_greater_than_20(
    square_numbers(
        filter_even(numbers)
    )
)

for num in pipeline:
    print(num)