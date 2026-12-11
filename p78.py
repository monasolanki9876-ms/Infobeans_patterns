n=int(input("Enter number:"))
i=1
while i<=n+n-1:
    print()
    if i<=n:
        j=n-i
        while j>=1:
            print(" ",end="")
            j-=1
        k=1
        while k<=i:
            print(k,end="") 
            k+=1
    elif i>n:
        j=i-n
        while j>=1:
            print(" ",end="")
            j-=1
        count=n+n-i
        k=1
        while k<=count:
            print(k,end="")
            k+=1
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


