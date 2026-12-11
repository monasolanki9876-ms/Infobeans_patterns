n=int(input("Enter number:"))
i=n
while i>=1:
    print()
    j=1
    while j<=n-i+1:
        print(" ",end="")
        j+=1
    k=i
    ch=65
    while k>=1:
        print(chr(ch),end=" ")
        ch+=1
        k-=1
    i-=1        
'''
 A B C D E
  A B C D
   A B C
    A B
     A
     '''
