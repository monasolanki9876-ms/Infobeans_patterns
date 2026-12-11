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
       if n>i>2 and i>k>1:
          print("*",end="")
       else:
          print("1",end="")
       k=k+1
    i=i+1         

'''

    1
   11
  1*1
 1**1
11111

'''