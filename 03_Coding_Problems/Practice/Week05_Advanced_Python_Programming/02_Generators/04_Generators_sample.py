def sample():
    print("Start")
    yield 10
    print("Middle")
    yield 20
    print("End")

result = sample()

print(next(result))
print(next(result))
print(next(result))

