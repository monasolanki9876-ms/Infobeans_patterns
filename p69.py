n=int(input("Enter number:"))
inc=1
i=n
while i>=1:
    print()
    j=1
    while j<=n-i+1:
        print(" ",end="")
        j+=1
    k=n+i-inc
    while k>=1:
        print("*",end="")
        k-=1  
    inc+=1    
    i-=1    
'''

 *********
  *******
   *****
    ***
     *
     '''    