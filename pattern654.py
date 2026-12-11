n=int(input("Enter number:"))
i=0
while i<=n:
    print()
    space=1
    while space<=i:
     print(" ",end="")
     space=space+1
    j=n
    while j>=i+1:
      print(j,end="") 
      j=j-1
    i=i+1  


'''

54321
 5432
  543
   54
    5

    '''