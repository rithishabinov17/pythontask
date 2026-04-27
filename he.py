#float ,string type
'''a=10,"hi"
print(a)
print(type(a))

a='hi'
print(a)
print(type(a))

w=19.67
print(type(w))'''
#type complx
'''s=(2+6j)
print(s)
print(type(s))'''
#in(true\false)
'''a=[10,20,30]
print(10 in a)
student=['abi','anbu','sri']
print('anbu' in student)
print('keerthi' not in student)'''
#is (true\false)
'''a=10
b=20
c=b
d=20
print(a==b)
print(c==d)
print(c is d)
a="hari"
b="hari"
print(a is b)'''
'''#is memory allocation not same false
a=[10,20,30]
b=[10,20,30]
print(a==b)#equal store
print(a is b)'''
#logical operators and , or ,not
a=5
b=10
'''print(a>b and a<b)# f t =>f
print(a>b and a==b)# f f=>f
print(a<b and a==b)#t f=>f
print(a!=b and a<b)# t t=> t
print(a>b or a<b)# f t =>t
print(a>b or a==b)# f f=>f
print(a<b or a==b)#t f=>t
print(a!=b or a<b)# t t=>t=>f
print(not(a==b))
print(not(a!=b or a<b))# t t=>t'''
#comparision or relational opera
'''a=20
b=10
print(a>b)
print(a<b)
print(a==b)
print(a!=b)
print(a<=b)
print(a>=b)'''

#assignment operators(calculatore)

'''x=10
print(x)
#x=x+5
x+=5
print(x)
x-=5
print(x)
x*=5
print(x)
x/=4
print(x)
x//=5
print(x)
x=20
x%=5
print(x)'''
#condtion check if/else
'''a=20
if(a==10):
    print('a is 10')
else:
    print('a is not equal to 10')'''
#user input get value
'''eshwar_plan=str(input("enter your plan"))
print(eshwar_plan)
num=int(input("enter the number"))
print(num)
salary=float(input("enter the number"))
print(salary)

eshwar_plan=str(input("enter your plan"))
print(eshwar_plan)'''
eng=int(input("enter the eng mark"))
tamil=int(input("enter the tamil mark"))
social=int(input("enter the soc mark"))
avg=(eng+tamil+social)/3
print(avg)
if(avg>95):
    print("a grade")
elif(avg>80):
    print("b grade")


