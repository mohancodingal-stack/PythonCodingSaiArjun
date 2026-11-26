#My Snack Shop
snack="Chips"
price=1.50
quantity=10
is_availabile= True
print("The snack is:" + snack)
print("The price is:", price )
print("The quantity is:", quantity )
print("Is the snack available:", is_availabile)
print(type(snack))
print(type(price))
print(type(quantity))
print(type(is_availabile))
totalprice= price*quantity
saleprice=price-0.25
print("The total value is:" , totalprice)
print("The sale price is:" , saleprice)
doublestock=quantity*2
print("The quantity is:",doublestock)
print("The price is under 2 dollars:", price<2)
print("There are more than 5 snacks in stock", quantity>5)
print("The price is equal to 1.50", price==1.50)
shopname= "my"+"snack"+"shop"
print(len(shopname))
print(shopname[0])
newprice=2.00
price,newprice=newprice,price
print(price)
