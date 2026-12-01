# Name Error
try:
    print(x)
except NameError:
    print("Name Error occurred")

# ZeroDivisionError
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")

# ValueError
try:
    n = int("abc")
except ValueError:
    print("Invalid value")

# IndexError
try:
    a = [10, 20, 30]
    print(a[5])
except IndexError:
    print("Index out of range")

print("Program completed")
