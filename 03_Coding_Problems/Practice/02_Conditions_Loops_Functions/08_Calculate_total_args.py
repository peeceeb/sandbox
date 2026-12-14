

def calculate_total(*args):
    total=0
    for num in args:
        total+=num

    return total

print(calculate_total(10,20,30))