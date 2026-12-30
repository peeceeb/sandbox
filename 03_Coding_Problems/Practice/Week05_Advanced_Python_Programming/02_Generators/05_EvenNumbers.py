n=10

def even_numbers(n):
    
    for num in range(2,n+1):
        if num%2==0:
            yield num          


numbers = even_numbers(10)
for num in numbers:
    print(num)


numbers = even_numbers(10)  
for num in numbers:
    print(num)