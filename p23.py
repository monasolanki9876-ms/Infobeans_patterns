n=int(input("Enter a number:"))
ch=97
i=1
while i<=n:
    print()
    j=1
    while j<=i:
        if n>i>2 and i>j>1:
            print(" ",end="")
        else:
            print(chr(ch),end="")
        j=j+1
        ch=ch+1
    i=i+1      


    '''      

a
bc
d f
g  j
klmno

'''