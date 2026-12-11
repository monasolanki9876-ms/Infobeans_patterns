n=int(input("Enter number:"))
i=n
while i>=1:
    print()
    j=1
    while j<=n-i:
        print(" ",end="")
        j=j+1
    k=i
    while k>=1:
        print(i,end="")
        k=k-1
    i=i-1        

'''
55555
 4444
  333
   22
    1

    '''
