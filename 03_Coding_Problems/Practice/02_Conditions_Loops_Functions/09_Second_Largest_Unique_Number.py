numbers = [10, 25, 30, 25, 40, 30, 50, 50]

# def second_largest(numbers):
#     distinct_nums=[]
#     for num in numbers:
#         if num not in distinct_nums:
#             distinct_nums.append(num)
#     second_largest=sorted(distinct_nums)
#     return second_largest[-2]

# print(second_largest(numbers))


def second_largest(numbers):
    largest = None
    second = None

    for num in numbers:
        if largest is None or num > largest:
            second = largest
            largest = num

        elif num != largest and (second is None or num > second):
            second = num

    return second