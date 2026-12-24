lst = [1, [2, 3], 4, [5, [6, 7, [8, 9]]]]

new_list = []

def unpack_list(data):
    for item in data:
        if isinstance(item, list):
            unpack_list(item)  # Recursively unpack the nested list
        else:
            new_list.append(item)

unpack_list(lst)

print(new_list)