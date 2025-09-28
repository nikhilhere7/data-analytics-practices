# we will use basics and while loops to encounter this excersie 
# compound interest calculator ,formula is amount=principle*(1+interest rate/100)time
principle=float(input("Enter the principle:"))
time=float(input("Enter the time:"))
rate=float(input("Enter the rate:"))

while principle<=0:
    principle("principal cant be zero and in negative")
    principle=float(input("Enter the principle:"))
print(f"this is your principal:{principle}")
while time<=0:
    time("time cant be zero and in negative")
    time=float(input("Enter the time:"))
print(f"this is your time:{time}")
while rate<=0:
    rate("interest rate cant be zero and in negative")
    rate=float(input("Enter the interest rate:"))
print(f"this is your interest rate:{rate}")
total = principle*pow((1+rate/100),time)
print(f"this is your amount:{total}")

# another ex based on bmi calculator -bmi=weight/pow(height)2
weight=float(input("Enter your weight:"))
height=float(input("Enter your height(only in cm):"))

while weight<=0:
    weight("weight cant be 0 or in negative try again :(")
    weight=float(input("Enter your weight:"))
else:
    print(f"your weight is:{weight}")
while height<=0:
    height("height cant be 0 or in negative try again :(")
    height=float(input("Enter your height:"))
print(f"your height is:{height}")

total=weight/pow((height),2)
print(f"your bmi is :{total:.2f}") # here :.2f is format operator 