names = []

for i in range(5):
    name = input("Enter a name: ")
    names.append(name)

print("The names are:", names)
names.reverse()
print(names)