n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=1
    while j<=i:
        if n>i>2 and i>j>1:
            print(" ",end="")
        else:
            if j%2==0:
                print("0",end="")
            else:
                print("1",end="")
        j=j+1
    i=i+1            


'''


1
10
1 1
1  0
10101

'''