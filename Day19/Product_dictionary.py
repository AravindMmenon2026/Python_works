product = {"id":1,"title":"lemon","price":1200,"category":"pickles"}
print(product["price"])
print(product["category"])

product = {"id":12,"title":"iphone","price":75000,"category":"mobile"}

#dictionary iteration:
for k in product:
    print (k,"=>",product[k])

#dictionary updation:
product["price"]=80000
print(product)

#dictionary adding:
product["brand"]="milma"
print(product)