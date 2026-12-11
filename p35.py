n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=n
    while j>=i:
        if n>i>1 and i<j<n: 
           print(" ",end="")
        else:
            print("*",end="")   
        j=j-1
    i=i+1    
       


'''

*****
*  *
* *
**
*


'''