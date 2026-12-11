n=int(input("Enter number:"))
i=n
while i>=1:
    print()
    j=0
    while j<=n-i:
        print(" ",end="")
        j=j+1
    k=i
    ch=65
    while k>=1:
        if k!=i and k!=1 and i!=n:
          print("_",end="")
        else:  
          print(chr(ch),end="")
        ch=ch+1
        k=k-1
    i=i-1    

'''
 ABCDE
  A__D
   A_C
    AB
     A
'''