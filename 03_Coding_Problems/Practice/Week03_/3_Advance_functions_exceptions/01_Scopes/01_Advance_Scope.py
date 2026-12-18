"""
Count: 15
Total: 120
"""


total = 100

def outer():
    count = 10

    def inner():
        nonlocal count
        count=15
        global total
        total=120

    inner()
    print("Count:", count)

outer()
print("Total:", total)