a= int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter number:"))
if a>=b and c:
    greatest=a

elif b>=a and b>=c:
    greatest=b

else:
    greatest=c

print("The greatest number is" ,greatest)
    