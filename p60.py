n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=1
    while j<=n-i:
        print(" ",end="")
        j=j+1
    k=1
    while k<=i:
        if k==1 or k==i or i==n:
           print("X",end=" ") 
        else:
           print("_",end=" ")      
        k=k+1
    i=i+1
'''    

    X
   X X
  X _ X
 X _ _ X
X X X X X
'''