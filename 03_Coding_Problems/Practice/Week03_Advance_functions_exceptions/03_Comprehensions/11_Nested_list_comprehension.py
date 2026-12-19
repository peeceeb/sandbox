matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

"""Extract all even numbers into a single list."""
expected_output=[2, 4, 6, 8]

Result=[num for num_list in matrix for num in num_list if num%2==0]
print(Result)