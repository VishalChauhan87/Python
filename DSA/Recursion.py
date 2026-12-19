"""n=5 #this is return  in while loop.
i=1
while i<=n:
    print(i)
    i+=1

    #now same thing we are writing by using recursion."""

n=5
i=1
"""def printNumber(i,n):
    if i>n:
        return
    print(i)
    printNumber(i+1,n)
printNumber(1,5)"""

#how to find factorial useing recursion 

n=int(input("Enter a number:"))
def fact(n):
    if n==0:
        return 1
    return n*fact(n-1)
print(fact(n))
    




