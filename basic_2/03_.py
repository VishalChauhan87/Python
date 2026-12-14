year=int(input("Enter a year:"))

if year%400==0:
    print("Yes it is leap year")

elif year%100==0:
    print("it is not a leap year")
elif year%4==0:
    print("leap year")
else:
    print("Not a leap year")