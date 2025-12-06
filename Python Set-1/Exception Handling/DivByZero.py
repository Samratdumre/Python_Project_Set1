num = int(input("Enter a number: "))
try:
    result = 100 / num
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")
