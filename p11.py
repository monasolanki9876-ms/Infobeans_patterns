n=int(input("Enter number:"))
i=1

while i<=n:
    print()
    j=1
    ch=65
    while j<=i:
        print(chr(ch),end="")
        j=j+1
        ch=ch+1
    i=i+1    


    '''

A
AB
ABC
ABCD
ABCDE

'''