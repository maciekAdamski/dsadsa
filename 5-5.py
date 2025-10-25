


inprice = input("price = ")
indiscount = input("discount= ")
price = int(inprice)
discount= int(indiscount)
price_with_discount = price*((100-discount)/100)
reduction = price*discount/100
print(price_with_discount)
print(reduction)