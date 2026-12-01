print('Enter the marks of:')
a=int(input('Mathematics:'))
b=int(input('Python:'))
c=int(input('Chemistry:'))
print('Total marks obtained:',a+b+c)
avg=(a+b+c)/3
print('Average marks obtained:',avg)
if avg>=80:
    g='Grade A'
elif avg>=60:
    g='Grade B'
else:
    g='Grade C'
print('Grade obtained:',g)
