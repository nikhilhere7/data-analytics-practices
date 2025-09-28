# dictionaries - a collection of {"key":"valve"} pairs . theyare orderded and changable and no duplication 

cars={"volkwagon":"virtus",
    "skoda":"slavia",
    "maruti":"vitara",
    "hyundai":"varna"}
for car in cars:
    print(car)
print(cars.get("maruti")) # get is use to find valve 
print(cars.get("germany")) # will print none 
cars.update({"maruti":"swift"}) # it will update the dic 
key=cars.keys()
print(key)
valves=cars.values()
print(valves) #only values will be there
item=cars.items()
print(item) # it will give all dic displayed 
for key,valve in item:
    print(f"{key}:{valves}")