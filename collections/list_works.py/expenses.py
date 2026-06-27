exepences=[11000,12000,10000,13000,14000,15000]
print("amount greater than 13500")
for amount in exepences:
    if amount>13500:
        print(amount)
print("amount<14k")
for amount in exepences:
        if amount<14000:
            print(amount)
print("====================================")
print("all expences bw 12k to 15k")
for amount in exepences:
     if amount in range(12000,15001):
        print(amount)