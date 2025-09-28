# petrol pump cart

vec_no=[]
price=[]
total=0

while True:
    vechile=(input("Enter your vehicle number(q for quit):"))
    if vechile == "q":
        break
    else:
        prices=float(input("Enter fuel price:"))
    vec_no.append(vechile)
    price.append(prices)

print=("--------your cart----------")

for vec in vec_no:
    print(vec, end="")

for prices in price:
    total=total+prices


        

