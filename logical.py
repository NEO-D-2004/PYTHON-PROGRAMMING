'''Sum of 1 to n'''

'''
n=int(input("n:"))
res=0
for i in range(1,n+1):
    if i%2==0:
        res+=i
        print(res)
    else:
        print()

'''
'''
#sum of natural numbers 
n=int(input('n:'))
print(n*(n+1)//2)

'''
'''
n=int(input("n:"))
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)

'''
#product of 1 to n odd numbers
#product of 1 to n even numbers
#product of n odd numbers
#product of 1-n odd numbers


'''Factors of N'''
'''
n=int(input('n:'))
for i in range(1,n+1):
    if n%i==0:
        print(i,end=" ")

'''


'''Count of Factors of N'''


n=int(input('n:'))
count=0
loop_counter=0
for i in range(2,n//2+1):
    loop_counter+=1
    if n%i==0:
        count+=1
        break
print(count)

#Prime or NoT a Prime Number
if count==0:
    print("Prime Number")
else:
    print("Not a Prime Number")
print(loop_counter)


