#input
a=int(input("Enter Value for a:"))
b=int(input("Enter Value for b:"))
c=int(input("Enter Value for c:"))
#display
print(f'Before Swap\n a:{a} \tb b:{b} \tb c:{c}')
#logic
'''
d=a
a=c
b=b
c=d

a=a*b*c
b=a//(b*c)
c=a//(b*c)
a=a//(b*c)

'''
a,b,c=c,b,a,
#display
print(f'After Swap\n a:{a} \tb b:{b} \tb c:{c}')