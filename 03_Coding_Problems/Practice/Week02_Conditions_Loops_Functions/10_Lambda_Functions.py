numbers = [2, 5, 8, 11, 14, 17, 20]

result = list(map(lambda x: x**2, filter(lambda x: x > 10, numbers)))

print(result)


res1=list(map(lambda x: x > 10, numbers))
print(res1)

res2=list(filter(lambda x:x**2, numbers))
print(res2)