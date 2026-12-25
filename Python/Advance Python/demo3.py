# a = [1, 2, 3]
# b = a
# b.append(4)
# print(a)

def add_items(items):
    items.append(5)

data = [1, 2, 3, 4]
add_items(data.copy())
print(data)