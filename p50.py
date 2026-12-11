n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=i
    while j>1:
        print(" ",end="")
        j=j-1
    k=1
    while k<=n-i+1:
        print(k,end="")
        k=k+1
    i=i+1        


'''
12345
 1234
  123
   12
    1
    '''
