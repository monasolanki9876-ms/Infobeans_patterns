n=int(input("Enter number:"))
inc=1
i=1
while i<=n:
    print()
    j=1
    while j<=n-i:
        print(" ",end="")
        j+=1
    k=1
    while k<inc+i:
        if k==(inc+i)/2:
            print("#",end="")
        else:
            print("*",end="")
        k+=1
    inc+=1
    i+=1
'''    

    #
   *#*
  **#**
 ***#***
****#****
'''