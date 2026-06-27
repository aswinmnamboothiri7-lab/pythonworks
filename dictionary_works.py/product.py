product={"id":1001,"title":"milk","price":25,"category":"milk products"}
print(product["price"])
print(product["title"])

for k in product:
    print(k,"=>",product[k])

product["price"]=30
print(product)
product["brand"]="milma"
print(product)
