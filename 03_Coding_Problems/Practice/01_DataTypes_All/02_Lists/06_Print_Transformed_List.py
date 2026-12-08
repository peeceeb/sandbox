numbers = [2, 5, 8, 3, 10, 7, 4]

expected_output=[4, 64, 100, 16]


def even_squared(numbers):
    result=[]
    for num in numbers:
        if num%2==0:
            result.append(num**2)
    return result

Result=even_squared(numbers)
print(Result)