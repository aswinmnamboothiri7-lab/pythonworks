number=(int(input("enter number...")))#23
product=1
while(number!=0):#23!=0
    digit=number%10
    product=product*digit
    number=number//10
print(product)
