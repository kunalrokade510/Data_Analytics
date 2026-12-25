x = 15   # global
def show():
    global x
    x = 5
    print(x)

show()

print(x)