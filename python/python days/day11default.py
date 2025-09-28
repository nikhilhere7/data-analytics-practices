# return-a default value is certain parameters,defualt is used when that arg. is omitted
# amking func flexible and reduce # of arguments
# for ex 
import time
# def module(start=0, end): #this will give error cause the default should be at last,
def module(end, start=0):
    for x in range(start,end+1):
        print(x)
        time.sleep(0.5)
       

module(10)
print("done!")