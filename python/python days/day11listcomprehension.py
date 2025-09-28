#list comprehensions:a concise way to create list in python
# compact and easier to read than traditional loops 
# syntax[expression for valve in iterator if condition]

# let do thios with the normal traditional method\
double=[]
for x in range(1, 11):
    double.append(x*2)

print(double)

# now with list comprehension
double=[x*2 for x in range(1,11)]
print(double)
square=[z*z for z in range(1,51)]
print(square)

# # lets understand this with condition 
square=[z*z for z in range(1,51) if z==9]
print(square)
# for even and odd 
even=[num for num in range(1,11) if num % 2==0]
print(even)
odd=[num for num in range(1,11) if num % 2==1]
print(odd)
