n=int(input("Enter number:"))
inc=1
i=1
while i<=n:
    print()
    j=1
    while j<=n-i:
        print(" ",end="")
        j=j+1
    k=1
    ch=65
    while k<i+inc:
        print(chr(ch),end="")
        ch=ch+1
        k=k+1
    inc+=1
    i=i+1    
'''
    A
   ABC
  ABCDE
 ABCDEFG
ABCDEFGHI
'''