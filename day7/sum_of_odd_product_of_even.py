total=0
product=1
for num in range(10,26):
    if num%2==0:
        total=total+num
    else:
        product=product*num

print("even number:",total)
print("odd number:",product)