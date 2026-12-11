n=int(input("Enter number:"))
i=1
while i<=n:
    print()
    j=1
    while j<=i:
       if i%2==0 and j%2!=0:
          print("0",end="")
       elif i%2!=0 and j%2==0:
          print("0",end="")    
       else:
          print("1",end="")   
       j=j+1
    i=i+1    


'''

1
01
101
0101
10101

'''