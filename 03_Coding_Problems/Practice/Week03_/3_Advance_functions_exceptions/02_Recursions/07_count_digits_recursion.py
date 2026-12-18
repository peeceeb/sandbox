def count_digits(n):
    if n == 0:
        return 0 #stop further recursive calls

    return 1 + count_digits(n // 10)


print(count_digits(5824))