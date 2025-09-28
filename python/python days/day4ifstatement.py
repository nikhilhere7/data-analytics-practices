# # if statement contains if , elif and elsewhere it is use to see the conditions,
# # some imp condtion operator
# # == equal
# # != not qual 
# # <= less then or eql to 
# # >= more then or eql to 
# #  you can add unlimited elif in if statement 
age=int(input("what is your age:"))

if age >=18:
    print("u are welcome to the party")
elif age == 0:
    print("get born")
else:
    print("no you are not allowed")
    
# lets use this if statement and opertors together for building a calculator
operators=input(("enter the type ofcal u want to perform(+,-,*,/,**,%):"))
number1=float(input("enter 1 number:"))
number2=float(input("enter 2 number:"))

if operators == '+':
    result=number1+number2
    print(result)
elif operators =='-':
    result=number1-number2
    print(result)
elif operators =='*':
    result=number1*number2
    print(result)
elif operators =='/':
    result=number1/number2
    print(result)
elif operators =='**':
    result=number1**number2
    print(result)
elif operators =='%':
    result=number1%number2
    print(result)
else :
    print('something is wrong ')

# in this excercise we will convert metre to cm and vice versa
distance=input('enter the metre or cm(m/c):')
if distance == 'm' :
    metre=int(input('enter the cm:'))
    dis=metre*100
    print(dis ,'cm')
elif distance =='c' :
    cm=int(input('enter the m:'))
    dis=cm/100
    print(dis , 'm')
else :
    print('invalid')



