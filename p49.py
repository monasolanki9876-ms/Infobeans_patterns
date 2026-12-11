n=int(input("Enter number:"))
i=1
while i<=n:
    space=1
    while space<=n-i:
        print(" ",end="")
        space+=1
    j=1
    while j<=i:
        if j%2==0:
            print("0",end="")
        else:
            print("1",end="")
        j=j+1
    print()        
    i=i+1    


'''
    1
   10
  101
 1010
10101
'''



