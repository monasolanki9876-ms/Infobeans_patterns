n=int(input("Enter number:"))
i=1
while i<=n+n-1:
    print()
    if i<=n:
        j=1
        while j<=i:
            if i==1 or j==1 or j==i:
                print(j,end="")
            else:
                print(" ",end="")
            j+=1
    elif i>n:
        count=n+n-i
        j=1
        while j<=count:
            if count==1 or j==1 or j==count:
                print(j,end="")
            else:
                print(" ",end="")
            j+=1
    i+=1
'''
1
12
1 3
1  4
1 3
12
1
'''    