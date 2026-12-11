n=int(input("Enter number:"))
i=n
while i>=1:
    print()
    j=0
    while j<=n-i:
        print(" ",end="")
        j=j+1
    k=i
    while k>=1:
        if k!=i and k!=1 and i!=n  :
          print("_",end="")
        else:
            print(i,end="")  
        k=k-1
    i=i-1    
'''
 55555
  4__4
   3_3
    22
     1
'''


