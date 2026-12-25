try:
    x = int(input("enter a no.: "))
    y = 10/x
    print(y)

except ValueError:
    print("Enter a valid no.")

except ZeroDivisionError:
    print("U can't divide by zero")

finally:
    print("Always run")