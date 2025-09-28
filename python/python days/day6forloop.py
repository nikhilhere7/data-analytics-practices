# for loop-excute a block of code in fix number of time unlike ehile loop who is infinite 
#           we can iterate over a range,string,sequnce ,etc.

# ex,
for x in range(1 ,11):
    print(x)
print("happy new yr")

for nikhil in range(1,11,3):
    print(nikhil)

    # for reversed the string in for loop
for x in reversed(range(1 ,11)):
    print(x)

    # lets use continue in for loop 
for x in range(1 ,11):
    if x == 5:
        continue
    else:
        print(x)

x=5
for x in range(1,x+1):
    print("@"*x)