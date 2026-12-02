numbers = (10, 20, 30, 20, 40, 20, 50)


def count_occurrences(numbers, target):
    count=0
    if target not in numbers:
        print("Target not found")
        
    for num in numbers:
        if num==target:
            count+=1
        else:
            count+=0
    return count

target=20
print(count_occurrences(numbers,target))


# 10/10 implementation
def count_occurrences2(numbers, target):
    return numbers.count(target)

numbers = (10, 20, 30, 20, 40, 20, 50)
target = 60

print(count_occurrences2(numbers, target))