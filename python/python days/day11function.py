# function=it is a block of code we can reuse 
# place () after the function name  to invoke it

def birthday(name,age):#here order of the function () matters birthday("nikhil",20) with this,
    print(f"happy birthday to {name}")
    print(f"you are {age} old")    
    print(f"happy birthday to {name}")
    print()
birthday("nikhil",20)
birthday("sanju",22)
birthday("raju",45)


def invoice(name,amount,date):
    print(f"name of the user:{name}")
    print(f"amount of the user:{amount}")
    print(f"date of payment:{date}")
    print()
invoice("nikhil",3500,"22/3/34")
invoice("raju",4500,"32/3/54")
invoice("sanju",5500,"12/3/34")

# return -statement is use to end the function
# and send the result back to user 

def username():
    first=input(f"first name of the user:")
    last=input(f"Enter your last name:")
    print()
    return first + "" + last
print(username()) 