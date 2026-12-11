n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=1
    while j<=n-i:
        print(" ",end="")
        j=j+1
    k=1
    while k<=i:
        print("*",end="")
        k=k+1
    i=i+1        


'''

    *
   **
  ***
 ****
*****
'''