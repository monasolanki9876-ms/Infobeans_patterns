n=int(input("Enter number:"))
inc=1
i=n
while i>=1:
    print()
    j=1
    while j<=n-i+1:
        print(" ",end="")
        j+=1
    k=1
    while k<=n+i-inc:
        print(k,end="")
        k+=1
    inc+=1
    i-=1
'''           

 123456789
  1234567
   12345
    123
     1
'''