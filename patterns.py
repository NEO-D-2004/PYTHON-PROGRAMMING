#print("*\n*\n*\n*\n")

#square & rectangle
'''
row=int(input("Row Count:"))
col=int(input("Col Count:"))
shape=input("Enter the character to print:")
for i in range (row):
    for j in range(col):
        print(shape,end=" ")
    print()

'''

#val
'''
row=int(input("Row Count:"))
col=int(input("Col Count:"))
shape=1
for i in range (row):
    for j in range(col):
        print(shape,end=" ")
        shape+=1
    print()
    if(shape>9):
        shape=1

'''


#triangle
'''

row=int(input("Row Count:"))
col=int(input("Col Count:"))
shape=input("Enter the character to print:")
for i in range (row):
    for j in range(i+1):
        print(shape,end=" ")
    print()

'''
'''

row=int(input("Row Count:"))
col=int(input("Col Count:"))
val=ord('A')
for i in range (row):
    for j in range(col):
        print(chr(val),end=" ")
    print()

'''
'''
row=int(input("Row Count:"))
col=int(input("Col Count:"))
val=ord('A') + row-1
for i in range (row):
    for j in range(col):
        print(chr(val),end=" ")
        
    print()
    val-=1
'''

'''
row=int(input("Row Count:"))
col=int(input("Col Count:"))
for i in range (row):
    val=ord('A') + col-1
    for j in range(col):
        print(chr(val),end=" ")
        val-=1
    print()
    
'''

'''

row=int(input("Row Count:"))
col=int(input("Col Count:"))
for i in range (row):
    val=1 + col-1
    for j in range(col):
        print(val,end=" ")
        val-=1
    print()

'''

'''
row=int(input("Row Count:"))
col=int(input("Col Count:"))
if col>4:
    col=4
for i in range (row):
    val=1 + col-1
    for j in range(col):
        print(val,end=" ")
        val-=1
    print()
'''
'''
row=int(input("Row Count:"))
col=int(input("Col Count:"))
val=1
for i in range (row):
    
    for j in range(col):
        if i%2==0:
            print(val,end=" ")
        else:
            print("*",end=" ")
        
    print()
    if i%2!=0:
        val+=1
'''
'''
n=int(input("n:"))
for i in range(n):
    for j in range(n-1-i):
        print('',end=" ")
    for k in range(i+1):
        print('*',end=" ")
    print()
'''
'''
import math 
n=int(input("n:"))
for i in range(n):
    for j in range(n-1-i):
        print('',end=" ")
    for k in range(i+1):
        print(math.comb(i,k),end=" ")
    print()

'''
'''

n=int(input("n:"))
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1 or (i==n//2 and j==n//2) :
            print('*',end=" ")
        else:
            print(' ',end=" ")
    print()

'''
'''

n=int(input('n:'))
for i in range(n):
    for j in range(2*n-1):
        if i==n-1 or i+j==n-1 or j-i==n-1:
            print('*',end=" ")
        else:
            print(' ',end=" ")
    print()

'''

n=int(input('n:'))
for i in range(n):
    for j in range(2*n-1):
        if i==0 or i==j or i+j==2*n-2:
            print('*',end=" ")
        else:
            print(' ',end=" ")
    print()


    
    






    
