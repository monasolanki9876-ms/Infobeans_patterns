
n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=1
    while j<=i:
        print(" ",end="")
        j=j+1
    k=1
    while k<=n-i+1:   
        if i==1 or k==1 or k==n-i+1:
           print(k, end="")
        else:
           print("_",end="")   
        k=k+1
    i=i+1        

'''
 12345
  1__4
   1_3
    12
     1
'''
