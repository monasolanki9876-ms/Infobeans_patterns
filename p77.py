n=int(input("Enter number:"))
i=1
while i<=n+n-1:
    print()
    if i<=n:
        j=1
        while j<=i:
            print(j,end="")
            j+=1
    elif i>n:
        j=1
        while j<=n+n-i:
          print(j,end="")
          j+=1
    i+=1              
'''

1
12
123
1234
123
12
1
'''