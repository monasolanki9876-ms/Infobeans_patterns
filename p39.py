n=int(input("Enter number:"))
i=n
while i>=1:
    if i%2==0:
     j=1
     while j<=i:
        print(j,end="")
        j=j+1
    else:
       j=i
       while j>=1:
          print(j,end="")
          j=j-1
    print()      
    i=i-1     



    '''

123456
54321
1234
321
12
1


'''
