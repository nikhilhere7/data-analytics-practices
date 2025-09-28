# nested loop-a loop within another loop(outer loop,inner loop)
# outer loop:
#   inner loop:
# this is for tables 
for x in range(1,9):
    for y in range(1,11):
        print(x,"*",y,"=",x*y,)
    print()
# lets do with rectangle

rows=int(input("Enter the rows:\n"))
columns=int(input("Enter the columns:\n"))
symbol=input("Enter your fav symbol:\n")

for row in range(rows):
    for column in range(columns):
        print(symbol,end=" ")
    print()
