# we will make a num pad with the help of data structures 
import time
num_pad=[[1,2,3],
        [4,5,6],
        [7,8,9],
        ["*",0,"#"]]

for row in num_pad:
    for num in row:
        print(num, end="    ")
    print()
print("------------number-----------")
number=int(input("Enter your number:"))
print(number)
time.sleep(1)
print("ringing.........")