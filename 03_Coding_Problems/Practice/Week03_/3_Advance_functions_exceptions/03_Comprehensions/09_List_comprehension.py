numbers = [10, 15, 20, 25, 30, 35]


result=[
    (num * 1 if num % 3 == 0 
    else num * 2 if num % 3==1 
    else num *3)
    for num in numbers
]

print(result)