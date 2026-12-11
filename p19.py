n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=1
    while j<=i:
        if n>i>2 and i>j>1:
            print(" ",end="")
        else:
            print("*",end="")
        j=j+1
    i=i+1      



'''

*
**
* *
*  *
*****

'''