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
        if k==1 or k==n+i-inc or i==n:
            print(k,end="")    
        else:
            print(" ",end="")
        k+=1
    inc+=1    
    i-=1 
'''    

 123456789
  1     7
   1   5
    1 3
     1
'''

