numbers = [10, 20, 10, 30, 20, 10, 40, 30]

def count_numbers(numbers):
    freq={}
    for num in numbers:
        if num in freq:
            freq[num]+=1
        else:
            freq[num]=1
    return freq

print(count_numbers(numbers))
