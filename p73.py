n=int(input("Enter number:"))
i=n
while i>=1:
    print()
    j=1
    while j<=n-i+1:
        print(" ",end="")
        j+=1
    k=i
    while k>=1:
        print(i,end=" ")
        k-=1
    i-=1     
'''    

 5 5 5 5 5
  4 4 4 4
   3 3 3
    2 2
     1
     '''