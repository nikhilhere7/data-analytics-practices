# we are building a menu card for mcd, and your can see the menu and then order their items.

menu={"mcCrisy veg":419,
      "mcCrisy non veg":519,
      "chicken nuggets":219,
      "chicken wrap":311,
      "veg wrap":242,
      "swarberry shake":299,
      "orea puffy":245}

print("---------menu------------")
for keys,valves in menu.items():
    print(f"{keys} : ${valves}")


cart=[]

print("------------------give your order here----------------")
while True:
    cus=input("Enter your order here(q to quit):")
    if cus =="q":
        break  
    else: 
        cart.append(cus)
print(cart)

