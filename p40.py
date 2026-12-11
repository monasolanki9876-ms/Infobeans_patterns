n=int(input("Enter number:"))
inc=1
star=1
i=1
while i<=n:
    print()
    j=1
    while j<=star:
        print("*",end="")
        j=j+1
    star=star+inc
    inc=inc+1
    i=i+1    


    '''

    *
    **
    ****
    *******
    ***********

    '''