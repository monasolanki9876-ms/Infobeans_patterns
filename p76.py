n=int(input("Enter number:"))
i=1
while i<=n+n-1:
    print()
    if i<=n:
        j=1
        while j<=i:
            print("x",end="")
            j+=1
    elif i>n:
        count=n+n-i+1
        j=count-1
        while j>=1:
            print("x",end="")
            j-=1
    i+=1   
'''
x
xx
xxx
xxxx
xxx
xx
x    

'''