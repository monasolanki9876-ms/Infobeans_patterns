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
        print(chr(ch),end=" ")
        ch=ch+1
        k=k+1    
    i=i+1    


'''
   A
   A B
  A B C
 A B C D
A B C D E
'''    