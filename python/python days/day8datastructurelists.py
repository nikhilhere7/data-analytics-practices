# data structure- this are the collection of variables 
# there are 4 type of data structure and they are : lists ,tuples,setd,dictionaries.
# lists = []- lits are changeable and ordered . duplication is ok 
cars=["mercedes","bmw","skoda","volkwagon"]
print(cars[0]) # display at index 1 
print(cars[:2]) # first two will print 
print(cars[::2])  # it will skip one and print next 
print(cars[-1]) # last element 
cars.sort()
# print(help(cars)) #this will help user to see syntax and some functions 
# as lists are changeable hence we can change it further
cars[0]="maruti"
for car in cars:
    print(car) # this is use to change the elements
# for add and remove and insert
cars.append("maruti")
cars.remove("skoda")
cars.insert(0,"tata")
print=(cars)