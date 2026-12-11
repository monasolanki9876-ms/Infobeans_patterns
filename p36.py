n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=n
    ch=65
    while j>=i:
        if n>i>1 and i<j<n:
          print(" ",end="")
        else:  
          print(chr(ch),end="")
        j=j-1
        ch=ch+1
    i=i+1


'''

ABCDE
A  D
A C
AB
A
'''