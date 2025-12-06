y=int(input("Enter a year"))

if y%400==0 :
    print("Leap year")
elif y%100==0:
    print("Not Leap year")
elif y%4==0:
    print(" leap year")
 
else:
    print("Not leap Year")
