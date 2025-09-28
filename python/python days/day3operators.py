import math
# Operators 
# now with this we will learn abt some operators which are mostly use,
int=10
int=int+1 #add 
int += 1 #another way 
int=int- 1 #sub
int -= 1 
int=int*1 #mul
int *= 1
int=int/ 1 #div
int /= 1
int=int**2 #exponential means 2**3=2*2*2
int **= 2
reminder=int%2 #modular 
reminder %=2

print(int)

# # now some important arimatic op
a=12
b=45
c=90
result=max(a,b,c)
print(result)
result=min(a,b,c)
print(result)
# let us use this in some formulas (volume of the sphere)
radius=float(input("enter the radius"))
result=4/3*math.pi*radius**3
print("the output is",result)
print(math.pi)

# some more logical opertors 
# logical condition are (and , or , not)
# and-both the condition are true 
# or-atleast one conditions are true 
# not-invert the condition (not false , not true)
# ex for 'or'
party=18
raining=False
if party >= 50 or party <= 0 or raining:
    print("party is cancelled")
else :
    print("party is scheduled")
# ex for 'and'
party=89
party=-5
raining=True
if party <= 50 and party >= 0 and raining:
    print("party is cancelled")
else :
    print("party is scheduled")
# ex for 'not'
party=50
raining=False
if party == 50 and not raining: # here not raining means raining= true if condition is false
    print("party is cancelled")
else :
    print("party is scheduled")

