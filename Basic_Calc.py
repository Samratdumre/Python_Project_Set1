def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def multiply(a, b):
    return a * b

def division(a, b):
    return a / b

def modulus(a, b):
    return a % b

def power(a, b):
    return a ** b

print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("5.Modulus")
print("6.Power")

choice = int(input("Enter choice (1-6): "))

x = float(input("Enter your first number: "))
y = float(input("Enter your second number: "))

if choice == 1:
    print("Result:", add(x, y))
elif choice == 2:
    print("Result:", sub(x, y))
elif choice == 3:
    print("Result:", multiply(x, y))
elif choice == 4:
    print("Result:", division(x, y))
elif choice == 5:
    print("Result:", modulus(x, y))
elif choice == 6:
    print("Result:", power(x, y))
else:
    print("Invalid choice")
