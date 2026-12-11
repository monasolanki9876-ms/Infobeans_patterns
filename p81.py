n=int(input("Enter number:"))
i=1
while i<=n+n-1:
    print()
    if i<=n:
      j=1
      while j<=n-i:
         print(" ",end="")
         j+=1
      k=1 
      while k<=2*i-1:
         print("*",end="")
         k+=1
    elif i>n:
      j=1
      while j<=i-n:
         print(" ",end="")
         j+=1
      count=2*n-i
      k=1  
      while k<=2*count-1:
         print("*",end="")
         k+=1
    i+=1     
