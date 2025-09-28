# while-else loop-excute some code WHILE some condition remains true 
age=int(input("Enter your age:"))
while age<0:
    print("invalid")
    age=int(input("Enter your age:"))
else:
    print(f"your age is :{age}")

# ex 2 
liqour=input("enter your fav liqour(type none if u dont drink)")

while liqour == "none":
    print("u are not allowed inparty , sorry")
    liqour=input("enter your fav liqour")
else:
    print("thank for choosing u are registered")

# break=is use to stop the loop 
count = 0
while count < 5:
    print(count)
    count = count + 1
    if count == 3:
        break                 
 # The above while loop only prints 0, 1, 2, but when it reaches 3 it stops.
#  continue- With the continue statement we can skip the current iteration, and continue with the next:
count = 0
while count < 5:
    if count == 3:
        count =count+1
        continue
    print(count) 
    count=count+1