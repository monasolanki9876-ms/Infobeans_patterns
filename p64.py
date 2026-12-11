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
    while k<i+inc:
        if k==1 or k==i+inc-1 or i==n:
           print("*",end="")
        else:
            print("_",end="")
        k+=1
    inc+=1
    i+=1         
'''

    *
   *_*
  *___*
 *_____*
*********
'''   
