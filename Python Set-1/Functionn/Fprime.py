def prime(n):      
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True



num = int(input("Enter a number: "))

if prime(num):      
    print(f"{num} is a Prime Number")
else:
    print(f"{num} is Not a Prime Number")
