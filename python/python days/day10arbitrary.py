# arbitrary argument:   *args:allows u to pass multiple non-key arg.
#                       **kwargs:allows u to pass multiple key arg.
# *unpaking operator

 # *args
def numebr(*args):
    print(type(args)) # here this act as a tuple 
    total=0
    for arg in args:
        total+=arg
    return total

print(numebr(1,2,3,4))    
       

# *kwargs
def address(**kwargs):
    for key,valve in kwargs.items():#this act as a dictionaries
        print(f"{key}:{valve}")

address(street="bhondve chowk",
         buliding="sai darshan",
         flat="302 a wing")

# lets do a ex based on both
def name_location(*args,**kwargs):
    for naml in args:
        print(naml,end=" ")
    print()
    
    if "apt" in kwargs:
        print("there is apt include")
        for keys,valve in kwargs.items():
            print(f"{keys}:{valve}")
    else:
        for keys,valve in kwargs.items():
            print(f"{keys}:{valve}")
    

name_location("MR","Nikhil","mahale",
            street="bhondve chowk",
            apt="_02020",# making this option
            buliding="sai darshan",
            flat="302 a wing")