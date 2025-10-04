a=10;
b=20;
print(a+b)


name=str(input('enter your name:'))
sub1=int(input('enter subject 1 marks:'))
sub2=int(input('enter subject 2 marks:'))
sub3=int(input('enter subject 3 marks:'))
avg=(sub1+sub2+sub3)/3
print('average is:',avg)
if(avg>=90):
    grade='A'
    print('A grade')
elif (avg>=75):
    grade='B'
    print('B')
else:
    grade='c'
    print('C')

print("average is:",round(avg,2))
print(name, "got a",grade, "with average", round(avg, 2))
     