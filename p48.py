n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=1
    while j<=n-i:
        print(" ",end="")
        j=j+1
    k=1
    ch=65
    while k<=i:
       if n>i>2 and i>k>1:
         print("_",end="") 
       else:
          print(chr(ch),end="") 
          
       k=k+1
       ch=ch+1
    i=i+1


'''
    A
   AB
  A_C
 A__D
ABCDE
'''