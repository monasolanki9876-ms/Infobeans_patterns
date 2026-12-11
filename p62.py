n=int(input("Enter number:"))
inc=1
i=1
while i<=n:
    print()
    j=1
    while j<=n-i:
        print(" ",end="")
        j=j+1
    k=1
    while k<i+inc:
        print(k,end="")
        k=k+1
    inc+=1
    i=i+1    
'''
   1
   123
  12345
 1234567
123456789
'''