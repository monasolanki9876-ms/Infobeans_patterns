n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=1
    while j<=n-i:
        print(" ",end="")
        j+=1
    k=1
    while k<=i:
        if k==1 or k==i:
            print("1",end=" ")
        else:
            print("*",end=" ")
        k+=1
    i+=1        